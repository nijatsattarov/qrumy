"""ru/tr/de, product landing pages, blog translation groups and fallback-language pages."""

import json
import re

import pytest
from django.utils import timezone

from apps.marketing.models import Post
from apps.marketing.seo_products import PRODUCTS

pytestmark = pytest.mark.django_db
LANGS = ["en", "az", "ru", "tr", "de", "hi"]


def _prefix(lang):
    return "" if lang == "en" else f"/{lang}"


def _types(body):
    types = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', body, re.S):
        data = json.loads(block)
        types += [n["@type"] for n in data.get("@graph", [])] or [data.get("@type")]
    return types


@pytest.mark.parametrize("lang", LANGS)
def test_home_in_every_language(client, lang):
    body = client.get(f"{_prefix(lang)}/").content.decode()
    assert f'<html lang="{lang}"' in body
    assert body.count("<h1") == 1
    for code in [*LANGS, "x-default"]:
        assert f'<link rel="alternate" hreflang="{code}"' in body
    for product in PRODUCTS:  # every product card links its landing page
        assert f'href="{_prefix(lang)}/{product.slug}/"' in body


@pytest.mark.parametrize("lang", LANGS)
def test_product_pages(client, lang):
    titles = set()
    for product in PRODUCTS:
        url = f"{_prefix(lang)}/{product.slug}/"
        r = client.get(url)
        assert r.status_code == 200, url
        body = r.content.decode()
        assert body.count("<h1") == 1
        assert f'rel="canonical" href="http://localhost:8000{url}"' in body
        assert 'content="index, follow' in body
        for code in [*LANGS, "x-default"]:
            assert f'<link rel="alternate" hreflang="{code}"' in body
        assert {"SoftwareApplication", "BreadcrumbList", "FAQPage", "Organization"} \
            <= set(_types(body))
        assert "marketing/screens/" in body and 'alt="' in body
        assert "/accounts/signup/" in body
        assert "data-track-endpoint" in body and 'data-track="cta_dynamic_click"' in body
        title = re.search(r"<title>(.*?)</title>", body, re.S).group(1).strip()
        assert len(title) <= 70, (url, title)
        desc = re.search(r'<meta name="description" content="([^"]*)"', body).group(1)
        assert 100 <= len(desc) <= 165, (url, desc)
        titles.add(title)
    assert len(titles) == len(PRODUCTS)


def test_product_page_of_unreleased_module_is_404(client, settings):
    settings.QRUMY_AVAILABLE_MODULES = ["qr"]
    assert client.get("/digital-menu/").status_code == 404
    assert client.get("/dynamic-qr-code-generator/").status_code == 200
    xml = client.get("/sitemap.xml").content.decode()
    assert "/digital-menu/" not in xml and "/dynamic-qr-code-generator/" in xml


def test_sitemap_lists_products_and_languages(client, settings):
    settings.SITE_URL = "https://qrumy.com"
    xml = client.get("/sitemap.xml").content.decode()
    for product in PRODUCTS:
        for lang in LANGS:
            assert f"<loc>https://qrumy.com{_prefix(lang)}/{product.slug}/</loc>" in xml
    assert "<loc>https://qrumy.com/ru/</loc>" in xml
    # Only English/Azerbaijani legal texts, contact pages and posts exist out of the box.
    assert "<loc>https://qrumy.com/ru/contact/</loc>" not in xml
    assert "<loc>https://qrumy.com/de/blog/</loc>" not in xml
    assert "<loc>https://qrumy.com/az/blog/</loc>" in xml


def test_fallback_language_pages_are_noindex(client):
    body = client.get("/ru/contact/").content.decode()
    assert 'content="noindex, follow"' in body and '<link rel="alternate"' not in body
    body = client.get("/az/contact/").content.decode()
    assert 'content="index, follow' in body
    assert '<link rel="alternate" hreflang="ru"' not in body
    assert '<link rel="alternate" hreflang="az"' in body
    body = client.get("/de/blog/").content.decode()  # no German posts published yet
    assert 'content="noindex, follow"' in body
    body = client.get("/hi/blog/").content.decode()  # no Hindi posts at all
    assert 'content="noindex, follow"' in body


def test_language_switcher_lists_every_language(client):
    body = client.get("/").content.decode()
    for name in ("English", "Azərbaycanca", "Русский", "Türkçe", "Deutsch", "हिन्दी"):
        assert name in body
    r = client.get("/lang/ru/?next=/digital-menu/")
    assert r.status_code == 302


def test_seeded_drafts_are_hidden_until_published(client):
    drafts = Post.objects.filter(published_at__isnull=True)
    assert drafts.filter(language="ru").count() >= 8
    assert set(drafts.values_list("language", flat=True)) == set(LANGS) - {"hi"}
    draft = drafts.get(language="ru", translation_group="static-vs-dynamic")
    assert client.get(f"/ru/blog/{draft.slug}/").status_code == 404
    draft.published_at = timezone.now()
    draft.save()
    body = client.get(f"/ru/blog/{draft.slug}/").content.decode()
    assert '<link rel="alternate" hreflang="ru"' in body
    en_url = "http://localhost:8000/blog/static-vs-dynamic/"
    assert f'<link rel="alternate" hreflang="en" href="{en_url}"' in body
    assert '<link rel="alternate" hreflang="az"' in body and 'hreflang="x-default"' in body
    # The English post now points back at the Russian version.
    en = client.get("/blog/static-vs-dynamic/").content.decode()
    assert f'hreflang="ru" href="http://localhost:8000/ru/blog/{draft.slug}/"' in en
    # Switching language on a post leads to that language's version.
    r = client.get("/ru/blog/static-vs-dynamic/")
    assert r.status_code == 302 and r["Location"] == f"/ru/blog/{draft.slug}/"


def test_blog_markup_numbered_list():
    from apps.marketing.templatetags.legal import content_markup

    html = content_markup("1. One <b>\n2. **Two**")
    assert html == "<ol><li>One &lt;b&gt;</li><li><strong>Two</strong></li></ol>"


def test_event_qr_product_page_and_hindi(client):
    body = client.get("/event-qr-code/").content.decode()
    assert "Event QR Code with RSVP and Check-in" in body
    assert "event-qr-en.webp" in body
    hi = client.get("/hi/event-qr-code/").content.decode()
    assert '<html lang="hi"' in hi and 'content="hi_IN"' in hi
    assert "इवेंट QR कोड" in hi
    home = client.get("/").content.decode()
    assert 'href="/event-qr-code/"' in home  # footer / product links reach the new page
