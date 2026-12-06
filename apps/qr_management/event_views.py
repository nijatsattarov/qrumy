"""Public side of event QR codes: event page, RSVP, ticket, check-in and .ics download.

Like every public endpoint behind a printed code, the tenant comes only from the short
code. Guests never see other guests. Check-in needs a signed-in member of the organizer's
organization who may edit content.
"""

from urllib.parse import quote

from django import forms
from django.contrib import messages
from django.db import transaction
from django.db.models import Sum
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone, translation
from django.utils.translation import gettext as _
from django.utils.translation import gettext_lazy
from django.views.decorators.cache import never_cache
from django.views.decorators.http import require_POST
from django_ratelimit.decorators import ratelimit

from apps.organizations.capabilities import has_capability

from . import event_calendar as cal
from .engine import QRStyle, render_svg
from .models import EventRSVP, QRCode

MAX_GUESTS = 10


class RSVPForm(forms.Form):
    name = forms.CharField(label=gettext_lazy("Your name"), max_length=120)
    email = forms.EmailField(label=gettext_lazy("Email"),
                             help_text=gettext_lazy("We send your ticket here."))
    phone = forms.CharField(label=gettext_lazy("Phone"), max_length=32, required=False)
    guests = forms.TypedChoiceField(label=gettext_lazy("People"), coerce=int, initial=1,
                                    choices=[(n, n) for n in range(1, MAX_GUESTS + 1)])
    consent = forms.BooleanField(required=True)
    website = forms.CharField(required=False)  # honeypot: people never see or fill it

    def __init__(self, *args, ask_phone=False, organizer="", **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["phone"].required = bool(ask_phone)
        if not ask_phone:
            del self.fields["phone"]
        self.fields["consent"].label = _(
            "I agree that %(organizer)s stores my details to manage this event.") % {
            "organizer": organizer}


def _organizer(info) -> str:
    return info["payload"].get("organizer") or info["org_name"]


def _taken(qr_id: int) -> int:
    return EventRSVP.objects.filter(qr_code_id=qr_id).aggregate(n=Sum("guests"))["n"] or 0


def _page_url(code: str) -> str:
    from django.conf import settings

    return f"{settings.QRUMY_QR_BASE_URL}{code}"


def calendar_context(p: dict, code: str) -> dict:
    t = cal.times(p)
    page_url = _page_url(code)
    return {
        "when_start": t.start.replace(tzinfo=None) if t else None,
        "when_end": t.end.replace(tzinfo=None) if t else None,
        "same_day": t.same_day if t else True,
        "tz_label": (p.get("timezone") or cal.DEFAULT_TZ).replace("_", " "),
        "location": cal.location(p),
        "google_url": cal.google_url(p, page_url), "outlook_url": cal.outlook_url(p, page_url),
        "ics_url": f"{page_url}/event.ics", "page_url": page_url,
        "maps_url": ("https://www.google.com/maps/search/?api=1&query="
                     + quote(cal.location(p)))
        if p.get("address") or p.get("venue") else "",
    }


def page(request, info, code, *, preview=False, form=None, status=200):
    """The event page shown when the code is scanned."""
    p = info["payload"]
    state = cal.state(p)
    capacity = p.get("capacity")
    taken = _taken(info["id"]) if p.get("rsvp") else 0
    full = bool(capacity) and taken >= int(capacity)
    rsvp_open = bool(p.get("rsvp")) and not p.get("registration_url") and state != "ended" \
        and not full
    if rsvp_open and form is None:
        form = RSVPForm(ask_phone=p.get("ask_phone"), organizer=_organizer(info))
    ctx = {"info": info, "p": p, "code": code, "preview": preview, "state": state,
           "form": form if rsvp_open else None, "full": full,
           "places_left": max(int(capacity) - taken, 0) if capacity else None,
           **calendar_context(p, code)}
    response = render(request, "qr_management/public/event.html", ctx, status=status)
    response["Cache-Control"] = "no-store"
    response["X-Robots-Tag"] = "noindex"
    return response


def _event_or_404(code: str):
    from .public import _load

    info = _load(code)
    if info["type"] != "event" or info["status"] != QRCode.Status.ACTIVE:
        raise Http404
    return info


def _send_ticket(rsvp: EventRSVP, info: dict, code: str) -> None:
    if not rsvp.email:
        return
    from apps.notifications.services import send_templated_email

    send_templated_email(
        to=rsvp.email, template="qr_management/email/event_ticket",
        context={"rsvp": rsvp, "p": info["payload"], "org_name": info["org_name"],
                 "ticket_url": rsvp.ticket_url, **calendar_context(info["payload"], code)},
        language=rsvp.language or None)


@never_cache
@require_POST
@ratelimit(key="ip", rate="10/m", method="POST", block=True)
@ratelimit(key="ip", rate="60/h", method="POST", block=True)
def rsvp_submit(request, code):
    info = _event_or_404(code)
    p = info["payload"]
    if not p.get("rsvp") or p.get("registration_url") or cal.state(p) == "ended":
        return redirect("qr_scan", code=code)
    form = RSVPForm(request.POST, ask_phone=p.get("ask_phone"), organizer=_organizer(info))
    if not form.is_valid():
        return page(request, info, code, form=form, status=400)
    data = form.cleaned_data
    if data.get("website"):  # a bot filled the hidden field: pretend it worked
        return redirect("qr_scan", code=code)
    with transaction.atomic():
        qr = QRCode.objects.select_for_update().get(pk=info["id"])
        existing = EventRSVP.objects.filter(qr_code=qr, email__iexact=data["email"]).first()
        if existing is not None:
            # Never show someone else's ticket to whoever knows their email: re-send it.
            transaction.on_commit(lambda: _send_ticket(existing, info, code))
            messages.info(request, _("This email is already registered. We sent the ticket "
                                     "to it again."))
            return redirect("qr_scan", code=code)
        capacity = p.get("capacity")
        if capacity and _taken(qr.pk) + data["guests"] > int(capacity):
            form.add_error("guests", _("Not enough places left."))
            return page(request, info, code, form=form, status=400)
        guest = EventRSVP.objects.create(
            organization_id=info["org"], qr_code=qr, name=data["name"].strip(),
            email=data["email"].strip().lower(), phone=data.get("phone", "").strip(),
            guests=data["guests"], consent=True,
            language=translation.get_language() or "")
        transaction.on_commit(lambda: _send_ticket(guest, info, code))
    return redirect("qr_event_ticket", code=code, token=guest.token)


def _checker(request, organization_id: int):
    """The signed-in user's membership if they may check guests in for this organizer."""
    if not request.user.is_authenticated:
        return None
    membership = request.user.memberships.filter(organization_id=organization_id).first()
    return membership if has_capability(membership, "content.edit") else None


@never_cache
def ticket(request, code, token):
    info = _event_or_404(code)
    guest = get_object_or_404(EventRSVP, qr_code_id=info["id"], token=token)
    p = info["payload"]
    svg = render_svg(guest.ticket_url, QRStyle.from_dict({}))
    response = render(request, "qr_management/public/event_ticket.html", {
        "info": info, "p": p, "code": code, "guest": guest, "svg": svg,
        "can_check_in": _checker(request, info["org"]) is not None,
        "state": cal.state(p), **calendar_context(p, code)})
    response["X-Robots-Tag"] = "noindex"
    response["Referrer-Policy"] = "same-origin"  # the token never leaks to other sites
    return response


@require_POST
@ratelimit(key="user_or_ip", rate="120/m", method="POST", block=True)
def check_in(request, code, token):
    info = _event_or_404(code)
    if _checker(request, info["org"]) is None:
        raise Http404
    guest = get_object_or_404(EventRSVP, qr_code_id=info["id"], token=token)
    if request.POST.get("undo") == "1":
        guest.checked_in_at, guest.checked_in_by = None, None
        messages.info(request, _("Check-in undone."))
    elif guest.checked_in_at is None:
        guest.checked_in_at, guest.checked_in_by = timezone.now(), request.user
        messages.success(request, _("%(name)s is checked in.") % {"name": guest.name})
    else:
        messages.warning(request, _("Already checked in."))
    guest.save(update_fields=["checked_in_at", "checked_in_by", "updated_at"])
    return redirect("qr_event_ticket", code=code, token=token)


@never_cache
def ics_download(request, code):
    info = _event_or_404(code)
    body = cal.ics(info["payload"], uid=f"{code}@qrumy.com", page_url=_page_url(code))
    if not body:
        raise Http404
    response = HttpResponse(body, content_type="text/calendar; charset=utf-8")
    response["Content-Disposition"] = 'attachment; filename="event.ics"'
    return response
