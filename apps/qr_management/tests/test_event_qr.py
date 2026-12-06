"""Event QR codes: page, calendar data, RSVP, tickets, check-in, guest list and emails."""

from datetime import timedelta
from unittest import mock

import pytest
from django.utils import timezone

from apps.qr_management import event_calendar as cal
from apps.qr_management.models import EventRSVP
from apps.qr_management.types import EventForm, get_type

pytestmark = pytest.mark.django_db


def _payload(**kw):
    start = (timezone.now() + timedelta(days=10)).astimezone(cal.zone("Asia/Baku"))
    p = {"title": "Product Meetup", "starts_at": start.strftime(cal.LOCAL_FORMAT),
         "ends_at": (start + timedelta(hours=2)).strftime(cal.LOCAL_FORMAT),
         "timezone": "Asia/Baku", "venue": "Hall B", "address": "Nizami 90, Baku",
         "description": "Demos; Q&A, networking", "organizer": "Acme", "rsvp": True,
         "reminders": True}
    p.update(kw)
    return p


@pytest.fixture
def event(make_org, make_qr):
    def _make(org=None, **kw):
        org = org or make_org()
        return make_qr(org, qr_type="event", name="Meetup", payload=_payload(**kw))
    return _make


def _rsvp(client, qr, **data):
    form = {"name": "Aysel", "email": "aysel@example.com", "guests": "2", "consent": "on",
            **data}
    return client.post(f"/q/{qr.short_code}/rsvp", form)


# ---------------------------------------------------------------- calendar data
def test_times_are_converted_from_the_venue_zone_to_utc():
    p = {"title": "X", "starts_at": "2026-12-20T18:00", "timezone": "Asia/Baku"}
    t = cal.times(p)
    assert t.start_utc.strftime("%H:%M") == "14:00"
    assert t.end - t.start == timedelta(hours=1)  # no end: one hour
    assert "DTSTART:20261220T140000Z" in cal.vevent(p)
    assert "dates=20261220T140000Z%2F20261220T150000Z" in cal.google_url(p)
    assert "startdt=2026-12-20T14%3A00%3A00Z" in cal.outlook_url(p)


def test_ics_escapes_and_folds_lines():
    p = {"title": "A, B; C", "starts_at": "2026-12-20T18:00", "timezone": "UTC",
         "description": "x" * 200}
    body = cal.ics(p, uid="abc@qrumy.com", page_url="https://qrumy.com/q/abc")
    assert body.startswith("BEGIN:VCALENDAR\r\n") and "SUMMARY:A\\, B\\; C" in body
    assert all(len(line.encode()) <= 75 for line in body.split("\r\n"))
    assert "UID:abc@qrumy.com" in body and "BEGIN:VALARM" in body


def test_event_form_validates_order_and_time_zone():
    form = EventForm({"title": "X", "starts_at": "2026-12-20T18:00",
                      "ends_at": "2026-12-20T17:00", "timezone": "Asia/Baku"})
    assert not form.is_valid() and "ends_at" in form.errors
    form = EventForm({"title": "X", "starts_at": "nope", "timezone": "Asia/Baku"})
    assert not form.is_valid() and "starts_at" in form.errors
    form = EventForm({"title": "X", "starts_at": "2026-12-20T18:00", "timezone": "Mars/Base"})
    assert not form.is_valid() and "timezone" in form.errors


def test_static_event_code_holds_a_vevent(make_org, make_qr):
    qr = make_qr(make_org(), qr_type="event", mode="static", payload=_payload())
    assert qr.encoded_content.startswith("BEGIN:VEVENT")
    assert get_type("event").listed


# ---------------------------------------------------------------- public page
def test_event_page_and_ics(client, event):
    qr = event()
    body = client.get(f"/q/{qr.short_code}").content.decode()
    assert "Product Meetup" in body and "Hall B" in body
    assert "calendar.google.com" in body and "outlook.live.com" in body
    assert f'/q/{qr.short_code}/rsvp' in body and 'name="consent"' in body
    r = client.get(f"/q/{qr.short_code}/event.ics")
    assert r["Content-Type"].startswith("text/calendar") and b"BEGIN:VEVENT" in r.content


def test_external_registration_replaces_rsvp(client, event):
    qr = event(registration_url="https://tickets.example.com/x")
    body = client.get(f"/q/{qr.short_code}").content.decode()
    assert "https://tickets.example.com/x" in body and "/rsvp" not in body
    assert _rsvp(client, qr).status_code == 302 and not EventRSVP.objects.exists()


def test_ended_event_shows_feedback_and_closes_rsvp(client, event):
    qr = event(starts_at="2020-01-01T10:00", ends_at="2020-01-01T12:00",
               feedback_url="https://example.com/survey")
    body = client.get(f"/q/{qr.short_code}").content.decode()
    assert "https://example.com/survey" in body and "/rsvp" not in body
    _rsvp(client, qr)
    assert not EventRSVP.objects.exists()


# ---------------------------------------------------------------- RSVP and tickets
def test_rsvp_creates_ticket_and_sends_it(client, event, django_capture_on_commit_callbacks):
    qr = event()
    with mock.patch("apps.notifications.services.send_email_task.delay") as send, \
            django_capture_on_commit_callbacks(execute=True):
        r = _rsvp(client, qr)
    guest = EventRSVP.objects.get()
    assert r.status_code == 302 and r["Location"] == f"/q/{qr.short_code}/t/{guest.token}"
    assert guest.organization == qr.organization and guest.guests == 2 and guest.consent
    assert send.call_count == 1 and guest.ticket_url in send.call_args.kwargs["text"]
    body = client.get(r["Location"]).content.decode()
    assert "Aysel" in body and "<svg" in body and "Check in" not in body  # guest view


def test_rsvp_needs_consent_and_blocks_duplicates(client, event):
    qr = event()
    assert _rsvp(client, qr, consent="").status_code == 400
    _rsvp(client, qr)
    r = _rsvp(client, qr, email="AYSEL@example.com", name="Someone else")
    assert r["Location"] == f"/q/{qr.short_code}"  # no ticket shown to whoever knows the email
    assert EventRSVP.objects.count() == 1


def test_capacity_is_enforced(client, event):
    qr = event(capacity=3)
    _rsvp(client, qr)  # 2 people
    assert _rsvp(client, qr, email="b@example.com", guests="2").status_code == 400
    _rsvp(client, qr, email="c@example.com", guests="1")
    assert EventRSVP.objects.count() == 2
    assert "This event is full" in client.get(f"/q/{qr.short_code}").content.decode()


def test_honeypot_creates_nothing(client, event):
    qr = event()
    _rsvp(client, qr, website="http://spam.example")
    assert not EventRSVP.objects.exists()


def test_paused_event_takes_no_rsvps(client, event):
    qr = event()
    qr.status = "paused"
    qr.save()
    assert _rsvp(client, qr).status_code == 404


# ---------------------------------------------------------------- check-in
def test_only_organization_editors_can_check_in(client, event, make_user, add_member,
                                                make_org):
    qr = event()
    _rsvp(client, qr)
    guest = EventRSVP.objects.get()
    url = f"/q/{qr.short_code}/t/{guest.token}/check-in"
    assert client.post(url).status_code == 404  # anonymous
    outsider = make_org(name="Other").owner
    client.force_login(outsider)
    assert client.post(url).status_code == 404
    viewer = make_user(email="viewer@example.com")
    add_member(qr.organization, viewer, role="viewer")
    client.force_login(viewer)
    assert client.post(url).status_code == 404
    client.force_login(qr.organization.owner)
    assert "Check in" in client.get(f"/q/{qr.short_code}/t/{guest.token}").content.decode()
    client.post(url)
    guest.refresh_from_db()
    assert guest.checked_in_at and guest.checked_in_by == qr.organization.owner
    client.post(url, {"undo": "1"})
    guest.refresh_from_db()
    assert guest.checked_in_at is None


def test_unknown_ticket_is_404(client, event):
    qr = event()
    assert client.get(f"/q/{qr.short_code}/t/nope").status_code == 404


# ---------------------------------------------------------------- organizer side
def test_detail_lists_guests_and_exports_csv(client, event, make_org):
    qr = event()
    _rsvp(client, qr, name="=HYPERLINK()")
    org = qr.organization
    client.force_login(org.owner)
    body = client.get(f"/app/{org.slug}/qr/{qr.pk}/").content.decode()
    assert 'id="guests"' in body and "aysel@example.com" in body
    csv = client.get(f"/app/{org.slug}/qr/{qr.pk}/rsvps.csv").content.decode()
    assert "'=HYPERLINK()" in csv and "aysel@example.com" in csv
    guest = EventRSVP.objects.get()
    client.post(f"/app/{org.slug}/qr/{qr.pk}/rsvps/{guest.pk}/check-in/")
    guest.refresh_from_db()
    assert guest.checked_in_at
    client.post(f"/app/{org.slug}/qr/{qr.pk}/rsvps/{guest.pk}/delete/")
    assert not EventRSVP.objects.exists()
    # Another organization cannot reach these guests.
    other = make_org(name="Other")
    client.force_login(other.owner)
    assert client.get(f"/app/{other.slug}/qr/{qr.pk}/rsvps.csv").status_code == 404


# ---------------------------------------------------------------- emails
def test_reminder_and_feedback_emails_are_sent_once(client, event):
    from apps.qr_management.tasks import send_event_emails

    soon = (timezone.now() + timedelta(hours=5)).astimezone(cal.zone("Asia/Baku"))
    qr = event(starts_at=soon.strftime(cal.LOCAL_FORMAT), ends_at="")
    _rsvp(client, qr)
    with mock.patch("apps.notifications.services.send_email_task.delay") as send:
        assert send_event_emails() == {"reminders": 1, "feedback": 0}
        assert send_event_emails() == {"reminders": 0, "feedback": 0}
    assert "Product Meetup" in send.call_args.kwargs["subject"]
    past = (timezone.now() - timedelta(hours=3)).astimezone(cal.zone("Asia/Baku"))
    qr.payload = {**qr.payload, "starts_at": past.strftime(cal.LOCAL_FORMAT),
                  "feedback_url": "https://example.com/s"}
    qr.save()
    with mock.patch("apps.notifications.services.send_email_task.delay") as send:
        assert send_event_emails() == {"reminders": 0, "feedback": 1}
        assert send_event_emails() == {"reminders": 0, "feedback": 0}
    assert "https://example.com/s" in send.call_args.kwargs["text"]
