"""Shared rules for images uploaded by customers and staff (cards, menus, blog, logos...).

Large photos are accepted and made smaller automatically instead of being rejected:

* ``check_image`` (model / form validator) only refuses files that are not real PNG, JPEG
  or WebP images, or that are larger than ``MAX_UPLOAD_BYTES`` (a generous safety cap).
* ``shrink`` / ``shrink_upload`` resize an image to at most ``MAX_SIDE`` pixels, fix the
  phone camera rotation, drop the metadata (EXIF, GPS) and re-encode it so it is roughly
  ``TARGET_BYTES`` or less. Small images are left exactly as they are.
* ``shrink_uploaded_images`` is a ``pre_save`` receiver (connected in ``CoreConfig``) that
  applies this to every new file in every ``ImageField``, so admin uploads are covered too.
"""

import contextlib
import io
import logging

from django.core.exceptions import ValidationError
from django.core.files.base import ContentFile
from django.core.files.uploadedfile import SimpleUploadedFile
from django.db import models
from django.utils.translation import gettext as _
from PIL import Image, ImageOps

from .utils import generate_token

logger = logging.getLogger(__name__)

MAX_UPLOAD_BYTES = 25 * 1024 * 1024  # raw upload cap; Nginx allows 30 MB request bodies
MAX_SIDE = 2048
TARGET_BYTES = 1_500_000
FORMATS = ("PNG", "JPEG", "WEBP")
CONTENT_TYPES = {"png": "image/png", "jpg": "image/jpeg", "webp": "image/webp"}


def check_image(file, *, formats=FORMATS) -> None:
    """Validator: a real PNG / JPEG / WebP image within the raw upload cap."""
    if file.size > MAX_UPLOAD_BYTES:
        raise ValidationError(_("The file must be %(mb)s MB or smaller.")
                              % {"mb": MAX_UPLOAD_BYTES // (1024 * 1024)})
    try:
        file.seek(0)
        with Image.open(file) as img:
            fmt = img.format
            img.verify()
    except Exception as exc:  # noqa: BLE001
        raise ValidationError(_("Upload a valid PNG, JPEG or WebP image.")) from exc
    finally:
        file.seek(0)
    if fmt not in formats:
        raise ValidationError(_("Upload a valid PNG, JPEG or WebP image."))


def validate_image(file) -> None:
    check_image(file)


def _has_alpha(img) -> bool:
    if img.mode in ("RGBA", "LA", "PA"):
        return img.getchannel("A").getextrema()[0] < 255
    return img.mode == "P" and "transparency" in img.info


def _encode(img, alpha: bool, target: int) -> tuple[bytes, str]:
    def save(fmt, **opts) -> bytes:
        buf = io.BytesIO()
        img.save(buf, fmt, **opts)
        return buf.getvalue()

    if alpha:
        data = save("PNG", optimize=True)
        if len(data) <= target:
            return data, "png"
        for quality in (88, 80, 70):
            data = save("WEBP", quality=quality, method=4)
            if len(data) <= target:
                break
        return data, "webp"
    for quality in (86, 78, 70, 62):
        data = save("JPEG", quality=quality, optimize=True, progressive=True)
        if len(data) <= target:
            break
    return data, "jpg"


def shrink(file, *, max_side: int = MAX_SIDE, target_bytes: int = TARGET_BYTES):
    """Return ``(data, ext)`` for a smaller copy, or ``None`` to keep the file as it is.

    ``None`` also means "not an image we handle" (PDF, broken file...): validation decides
    what happens to those. Never raises.
    """
    try:
        file.seek(0)
        size = file.size
        with Image.open(file) as img:
            if img.format not in FORMATS:
                return None
            if size <= target_bytes and max(img.size) <= max_side:
                return None
            if img.format == "JPEG":
                img.draft("RGB", (max_side, max_side))  # fast, low-memory decode of big photos
            img = ImageOps.exif_transpose(img)
            alpha = _has_alpha(img)
            img = img.convert("RGBA" if alpha else "RGB")
            side = max_side
            while True:
                img.thumbnail((side, side), Image.Resampling.LANCZOS)
                data, ext = _encode(img, alpha, target_bytes)
                if len(data) <= target_bytes or side <= 640:
                    return data, ext
                side = int(side * 0.75)
    except Exception:  # noqa: BLE001 — leave the decision to the validators
        logger.info("Could not shrink an uploaded image", exc_info=True)
        return None
    finally:
        with contextlib.suppress(Exception):
            file.seek(0)


def _renamed(name: str, ext: str) -> str:
    base = (name or "image").rsplit("/", 1)[-1].rsplit(".", 1)[0][:80] or "image"
    return f"{base}.{ext}"


def shrink_upload(upload, *, max_side: int = MAX_SIDE, target_bytes: int = TARGET_BYTES):
    """Return a smaller ``UploadedFile`` for a big image, else the upload unchanged."""
    if not upload:
        return upload
    result = shrink(upload, max_side=max_side, target_bytes=target_bytes)
    if result is None:
        return upload
    data, ext = result
    return SimpleUploadedFile(_renamed(upload.name, ext), data, CONTENT_TYPES[ext])


def shrink_uploaded_images(sender, instance, raw=False, **kwargs) -> None:
    """``pre_save``: make every newly uploaded file in an ``ImageField`` smaller."""
    if raw:
        return
    for field in instance._meta.concrete_fields:
        if not isinstance(field, models.ImageField):
            continue
        fieldfile = getattr(instance, field.attname, None)
        if not fieldfile or getattr(fieldfile, "_committed", True):
            continue
        result = shrink(fieldfile.file)
        if result is None:
            continue
        data, ext = result
        name = _renamed(fieldfile.name, ext)
        fieldfile.file = ContentFile(data, name=name)
        fieldfile.name = name
        fieldfile.__dict__.pop("_dimensions_cache", None)


def public_path(folder: str, filename: str) -> str:
    ext = filename.rsplit(".", 1)[-1].lower() if "." in filename else "jpg"
    if ext not in ("png", "jpg", "jpeg", "webp"):
        ext = "jpg"
    return f"public/{folder}/{generate_token(12)}.{ext}"
