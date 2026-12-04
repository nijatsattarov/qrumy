"""Big photos are accepted and made smaller instead of being rejected."""

import io
import os

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django.utils import translation
from PIL import Image

from apps.core import images

MB = 1024 * 1024


def _noise(w, h, fmt="JPEG", mode="RGB", **opts) -> bytes:
    img = Image.frombytes(mode, (w, h), os.urandom(w * h * len(mode)))
    buf = io.BytesIO()
    img.save(buf, fmt, **opts)
    return buf.getvalue()


def _upload(data, name="photo.jpg", ct="image/jpeg"):
    return SimpleUploadedFile(name, data, ct)


@pytest.fixture(scope="module")
def big_jpeg() -> bytes:
    data = _noise(3600, 2400, quality=95)
    assert len(data) > 5 * MB  # bigger than the old 5 MB limit
    return data


def test_big_photo_passes_validation_and_is_resized(big_jpeg):
    up = _upload(big_jpeg)
    images.check_image(up)  # no "must be 5 MB or smaller" any more
    small = images.shrink_upload(up)
    assert small.size <= images.TARGET_BYTES and small.name == "photo.jpg"
    with Image.open(small) as img:
        assert max(img.size) <= images.MAX_SIDE and img.format == "JPEG"


def test_small_image_is_left_untouched():
    data = _noise(300, 200, quality=80)
    up = _upload(data)
    assert images.shrink_upload(up) is up


def test_phone_rotation_is_applied_and_metadata_dropped():
    img = Image.frombytes("RGB", (3000, 1000), os.urandom(3000 * 1000 * 3))
    exif = Image.Exif()
    exif[0x0112] = 6  # "rotate 90° clockwise" as phones write it
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=95, exif=exif)
    out = images.shrink_upload(_upload(buf.getvalue()))
    with Image.open(out) as res:
        assert res.height > res.width  # portrait now
        assert not res.getexif().get(0x0112)


def test_transparent_logo_keeps_transparency():
    data = _noise(2600, 2600, fmt="PNG", mode="RGBA")
    out = images.shrink_upload(_upload(data, "logo.png", "image/png"))
    with Image.open(out) as res:
        assert res.mode in ("RGBA", "LA", "P") and max(res.size) <= images.MAX_SIDE
        assert out.name.rsplit(".", 1)[1] in ("png", "webp")


def test_pdf_and_broken_files_are_not_touched():
    pdf = _upload(b"%PDF-1.7\n" + b"x" * 3 * MB, "a.pdf", "application/pdf")
    assert images.shrink_upload(pdf) is pdf
    broken = _upload(b"not an image" * 1000)
    assert images.shrink_upload(broken) is broken
    with translation.override("en"), pytest.raises(Exception, match="valid PNG"):
        images.check_image(broken)


def test_absurdly_large_upload_still_refused():
    class Huge(io.BytesIO):
        size = images.MAX_UPLOAD_BYTES + 1
    with translation.override("en"), pytest.raises(Exception, match="25 MB"):
        images.check_image(Huge(b""))


@pytest.mark.django_db
def test_admin_blog_cover_is_resized_on_save(big_jpeg):
    from django.utils import timezone

    from apps.marketing.models import Post

    post = Post(language="en", title="Big", slug="big", excerpt="x", body="x",
                published_at=timezone.now(), cover=_upload(big_jpeg, "cover.jpg"))
    post.full_clean()
    post.save()
    post.refresh_from_db()
    assert post.cover.size <= images.TARGET_BYTES
    with Image.open(post.cover) as img:
        assert max(img.size) <= images.MAX_SIDE


def test_qr_logo_any_size_is_accepted(big_jpeg):
    from apps.qr_management.forms import MAX_LOGO_BYTES, StyleForm

    form = StyleForm({"s-fg": "#101B3A", "s-bg": "#FFFFFF", "s-eye_color": "#101B3A",
                      "s-module_shape": "square", "s-eye_frame": "square",
                      "s-eye_ball": "square", "s-frame": "none", "s-frame_color": "#101B3A"},
                     {"s-logo": _upload(big_jpeg, "logo.jpg")}, prefix="s")
    assert form.is_valid(), form.errors
    assert form.cleaned_data["logo"].size <= MAX_LOGO_BYTES
