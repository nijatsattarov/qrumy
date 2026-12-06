"""More blog articles, added as DRAFTS for an editor to review and publish in the admin.

Additive only: links the starter posts into translation groups when they have no group
yet, and adds a draft only when its slug is free in that language and the language has
no version of that article yet. Posts edited in the admin are never touched."""

from pathlib import Path

from django.db import migrations

DRAFTS = Path(__file__).resolve().parent.parent / "blog_seed" / "drafts"
STARTER_GROUPS = {"qr-feedback": "qr-feedback", "qr-kod-ile-musteri-reyi": "qr-feedback",
                  "static-vs-dynamic": "static-vs-dynamic",
                  "statik-ve-dinamik-qr-kod": "static-vs-dynamic"}


def parse(path: Path) -> dict:
    head, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
    meta = dict(line.split(": ", 1) for line in head.strip().splitlines())
    return {**meta, "body": body.strip()}


def seed(apps, schema_editor):
    from django.core.files.base import ContentFile

    from apps.core.utils import generate_token
    from apps.marketing.covers import make_cover

    Post = apps.get_model("marketing", "Post")
    for slug, group in STARTER_GROUPS.items():
        Post.objects.filter(slug=slug, translation_group="").update(translation_group=group)
    for path in sorted(DRAFTS.glob("*.txt")):
        group, lang = path.stem.rsplit("_", 1)
        data = parse(path)
        if (Post.objects.filter(language=lang, slug=data["slug"]).exists()
                or Post.objects.filter(language=lang, translation_group=group).exists()):
            continue
        post = Post(language=lang, slug=data["slug"], title=data["title"],
                    excerpt=data["excerpt"][:300], body=data["body"],
                    keywords=data.get("keywords", ""), translation_group=group,
                    cover_alt=data["title"][:160], published_at=None)
        post.cover.save(f"public/blog/{generate_token(12)}.jpg",
                        ContentFile(make_cover(post.title, "Qrumy blog")), save=False)
        post.save()


def unseed(apps, schema_editor):
    """Removes only the seeded drafts that were never published."""
    Post = apps.get_model("marketing", "Post")
    for path in DRAFTS.glob("*.txt"):
        group, lang = path.stem.rsplit("_", 1)
        Post.objects.filter(language=lang, slug=parse(path)["slug"], translation_group=group,
                            published_at__isnull=True, images__isnull=True).delete()


class Migration(migrations.Migration):
    dependencies = [("marketing", "0012_post_translation_group")]
    operations = [migrations.RunPython(seed, unseed)]
