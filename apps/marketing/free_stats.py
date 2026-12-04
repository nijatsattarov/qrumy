"""Numbers for the admin page about the free (no sign-up) QR generator.

Everything comes from the anonymous daily ``SiteEvent`` counters: no cookies, no IPs, no
personal data. Bots are never counted (see ``generator._track``).
"""

import json
from datetime import timedelta

from django.db.models import Sum
from django.utils import timezone
from django.utils.formats import number_format
from django.utils.translation import gettext as _
from django.utils.translation import gettext_lazy

from apps.qr_management.types import get_type

from .models import SiteEvent

PERIODS = (("7", gettext_lazy("7 days")), ("30", gettext_lazy("30 days")),
           ("90", gettext_lazy("90 days")), ("365", gettext_lazy("12 months")),
           ("all", gettext_lazy("All time")))
EVENTS = ("qr_generated", "qr_download_png", "qr_download_svg", "qr_type_selected",
          "qr_generated_type", "qr_download_type", "tool_view")


def _fmt(n) -> str:
    return number_format(n or 0, force_grouping=True)


def _pct(part, whole) -> str:
    return f"{part / whole * 100:.1f}%" if whole else "—"


def _type_label(key: str) -> str:
    try:
        return str(get_type(key).label)
    except Exception:  # noqa: BLE001 — a type that no longer exists
        return key


def _page_label(page: str) -> str:
    if page in ("", "home"):
        return _("Homepage")
    return page.removeprefix("tool:")


def compute(period: str = "30") -> dict:
    if period not in dict(PERIODS):
        period = "30"
    today = timezone.localdate()
    rows = SiteEvent.objects.filter(name__in=EVENTS)
    if period != "all":
        start = today - timedelta(days=int(period) - 1)
        rows = rows.filter(day__gte=start)
    else:
        first = rows.order_by("day").values_list("day", flat=True).first() or today
        start = max(first, today - timedelta(days=364))

    totals = dict(rows.values_list("name").annotate(n=Sum("count")))
    generated = totals.get("qr_generated", 0)
    png, svg = totals.get("qr_download_png", 0), totals.get("qr_download_svg", 0)
    downloads = png + svg
    today_rows = dict(SiteEvent.objects.filter(day=today, name__in=EVENTS)
                      .values_list("name").annotate(n=Sum("count")))
    today_downloads = (today_rows.get("qr_download_png", 0)
                       + today_rows.get("qr_download_svg", 0))

    kpis = [
        {"title": _("QR codes generated"), "value": _fmt(generated),
         "note": _("%(n)s today") % {"n": _fmt(today_rows.get("qr_generated", 0))},
         "icon": "qr_code_2"},
        {"title": _("Downloads"), "value": _fmt(downloads),
         "note": _("PNG %(p)s · SVG %(s)s") % {"p": _fmt(png), "s": _fmt(svg)},
         "icon": "download"},
        {"title": _("Download rate"), "value": _pct(downloads, generated),
         "note": _("downloads per generated code"), "icon": "percent"},
        {"title": _("Downloads today"), "value": _fmt(today_downloads),
         "note": _("%(n)s type changes in the period") % {
             "n": _fmt(totals.get("qr_type_selected", 0))},
         "icon": "today"},
    ]

    # Daily chart (at most the last 12 months, so the chart stays readable).
    per_day: dict = {}
    for name, day, n in (rows.filter(day__gte=start,
                                     name__in=["qr_generated", "qr_download_png",
                                               "qr_download_svg"])
                         .values_list("name", "day").annotate(n=Sum("count"))):
        bucket = per_day.setdefault(day, [0, 0])
        bucket[0 if name == "qr_generated" else 1] += n
    labels, gen_series, dl_series = [], [], []
    for i in range((today - start).days + 1):
        d = start + timedelta(days=i)
        labels.append(d.strftime("%d.%m"))
        g, dl = per_day.get(d, [0, 0])
        gen_series.append(g)
        dl_series.append(dl)
    chart = json.dumps({"labels": labels, "datasets": [
        {"label": _("Generated"), "data": gen_series,
         "backgroundColor": "var(--color-primary-600)"},
        {"label": _("Downloads"), "data": dl_series,
         "backgroundColor": "var(--color-primary-300)"},
    ]})

    # By QR type.
    by_type: dict[str, list[int]] = {}
    for name, page, n in (rows.filter(name__in=["qr_generated_type", "qr_download_type"])
                          .values_list("name", "page").annotate(n=Sum("count"))):
        key = page.removeprefix("type:")
        bucket = by_type.setdefault(key, [0, 0])
        bucket[0 if name == "qr_generated_type" else 1] += n
    typed_total = sum(v[0] for v in by_type.values())
    type_rows = [[_type_label(k), _fmt(g), _pct(g, typed_total), _fmt(dl), _pct(dl, g)]
                 for k, (g, dl) in sorted(by_type.items(), key=lambda kv: -kv[1][0])]

    # By page the generator was used on (homepage or a free tool landing page).
    by_page: dict[str, list[int]] = {}
    for name, page, n in (rows.filter(name__in=["qr_generated", "qr_download_png",
                                                "qr_download_svg", "tool_view"])
                          .values_list("name", "page").annotate(n=Sum("count"))):
        bucket = by_page.setdefault(page or "home", [0, 0, 0])
        bucket[{"tool_view": 0, "qr_generated": 1}.get(name, 2)] += n
    # Homepage visits are not counted (only free tool landing pages are), hence "—".
    page_rows = [[_page_label(k), _fmt(v) if v else "—", _fmt(g), _fmt(dl), _pct(g, v)]
                 for k, (v, g, dl) in sorted(by_page.items(), key=lambda kv: -kv[1][1])
                 if g or dl or v]

    # By language.
    lang_rows = []
    by_lang = (rows.filter(name="qr_generated").values("language").annotate(n=Sum("count"))
               .order_by("-n"))
    for r in by_lang:
        lang_rows.append([(r["language"] or "—").upper(), _fmt(r["n"]), _pct(r["n"], generated)])

    return {
        "period": period,
        "periods": PERIODS,
        "kpis": kpis,
        "chart": chart,
        "by_type": {"headers": [_("QR type"), _("Generated"), _("Share of total"), _("Downloads"),
                                _("Download rate")], "rows": type_rows},
        "by_page": {"headers": [_("Page"), _("Page views"), _("Generated"), _("Downloads"),
                                _("Generated per view")], "rows": page_rows},
        "by_language": {"headers": [_("Language"), _("Generated"), _("Share of total")],
                        "rows": lang_rows},
        "has_data": bool(generated or downloads or totals.get("tool_view")),
    }
