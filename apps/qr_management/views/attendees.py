"""Guests who registered on an event QR code: list, check-in, removal and CSV export."""

import csv

from django.contrib import messages
from django.db.models import Count, Q, Sum
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from apps.audit_logs.services import record
from apps.organizations.permissions import require_capability, require_module

from ..models import EventRSVP, QRCode


def _event(request, pk):
    return get_object_or_404(QRCode.objects.for_org(request.organization).live(), pk=pk,
                             qr_type="event")


def summary(qr) -> dict:
    """Numbers and the latest guests for the QR detail page."""
    rsvps = EventRSVP.objects.for_org(qr.organization).filter(qr_code=qr)
    totals = rsvps.aggregate(registrations=Count("id"), people=Sum("guests"),
                             checked_in=Count("id", filter=Q(checked_in_at__isnull=False)),
                             people_in=Sum("guests", filter=Q(checked_in_at__isnull=False)))
    return {"totals": {k: v or 0 for k, v in totals.items()},
            "guests": list(rsvps[:200]), "more": max((totals["registrations"] or 0) - 200, 0)}


def _safe(value: str) -> str:
    value = str(value or "")
    return "'" + value if value[:1] in ("=", "+", "-", "@") else value  # formula injection


@require_module("qr")
@require_capability("content.edit")
def export(request, org_slug, pk):
    qr = _event(request, pk)
    resp = HttpResponse(content_type="text/csv; charset=utf-8")
    name = qr.short_code or qr.pk
    resp["Content-Disposition"] = f'attachment; filename="qrumy-rsvps-{name}.csv"'
    resp.write("﻿")  # Excel-friendly UTF-8
    writer = csv.writer(resp)
    writer.writerow(["name", "email", "phone", "people", "registered_at", "checked_in_at"])
    guests = EventRSVP.objects.for_org(request.organization).filter(qr_code=qr)
    for g in guests.order_by("created_at"):
        writer.writerow([_safe(g.name), _safe(g.email), _safe(g.phone), g.guests,
                         g.created_at.isoformat(),
                         g.checked_in_at.isoformat() if g.checked_in_at else ""])
    record("qr.rsvps_exported", actor=request.user, organization=request.organization,
           target=qr, request=request)
    return resp


@require_module("qr")
@require_capability("content.edit")
@require_POST
def toggle_check_in(request, org_slug, pk, rsvp_id):
    qr = _event(request, pk)
    guest = get_object_or_404(EventRSVP.objects.for_org(request.organization), qr_code=qr,
                              pk=rsvp_id)
    if guest.checked_in_at:
        guest.checked_in_at, guest.checked_in_by = None, None
    else:
        guest.checked_in_at, guest.checked_in_by = timezone.now(), request.user
    guest.save(update_fields=["checked_in_at", "checked_in_by", "updated_at"])
    return redirect(f"{_detail(org_slug, pk)}#guests")


@require_module("qr")
@require_capability("content.delete")
@require_POST
def delete(request, org_slug, pk, rsvp_id):
    qr = _event(request, pk)
    guest = get_object_or_404(EventRSVP.objects.for_org(request.organization), qr_code=qr,
                              pk=rsvp_id)
    guest.delete()
    record("qr.rsvp_deleted", actor=request.user, organization=request.organization,
           target=qr, request=request)
    messages.success(request, _("Registration removed."))
    return redirect(f"{_detail(org_slug, pk)}#guests")


def _detail(org_slug, pk):
    from django.urls import reverse

    return reverse("qr_detail", kwargs={"org_slug": org_slug, "pk": pk})
