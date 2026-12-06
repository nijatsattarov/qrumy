"""Event QR emails: a reminder about a day before and a feedback request after the event."""

from datetime import timedelta

from celery import shared_task
from django.utils import timezone

REMIND_BEFORE = timedelta(hours=24)
FEEDBACK_AFTER = timedelta(hours=1)
FEEDBACK_WINDOW = timedelta(days=3)  # don't ask about events that ended long ago


@shared_task
def send_event_emails() -> dict:
    from apps.notifications.services import send_templated_email

    from . import event_calendar as cal
    from .event_views import calendar_context
    from .models import EventRSVP, QRCode

    now = timezone.now()
    sent = {"reminders": 0, "feedback": 0}
    events = (QRCode.objects.filter(qr_type="event", mode=QRCode.Mode.DYNAMIC,
                                    status=QRCode.Status.ACTIVE, deleted_at__isnull=True,
                                    organization__status="active")
              .select_related("organization"))
    for qr in events.iterator():
        p, t = qr.payload, cal.times(qr.payload)
        if t is None or not p.get("rsvp"):
            continue
        remind = bool(p.get("reminders")) and now < t.start_utc <= now + REMIND_BEFORE
        feedback = bool(p.get("feedback_url")) and \
            t.end_utc + FEEDBACK_AFTER <= now < t.end_utc + FEEDBACK_WINDOW
        if not (remind or feedback):
            continue
        ctx = {"p": p, "org_name": qr.organization.name,
               **calendar_context(p, qr.short_code)}
        guests = EventRSVP.objects.filter(qr_code=qr).exclude(email="")
        if remind:
            for guest in guests.filter(reminder_sent_at__isnull=True):
                send_templated_email(to=guest.email, template="qr_management/email/event_reminder",
                                     context={**ctx, "rsvp": guest, "ticket_url": guest.ticket_url},
                                     language=guest.language or None)
                EventRSVP.objects.filter(pk=guest.pk).update(reminder_sent_at=now)
                sent["reminders"] += 1
        if feedback:
            for guest in guests.filter(feedback_sent_at__isnull=True):
                send_templated_email(to=guest.email, template="qr_management/email/event_feedback",
                                     context={**ctx, "rsvp": guest},
                                     language=guest.language or None)
                EventRSVP.objects.filter(pk=guest.pk).update(feedback_sent_at=now)
                sent["feedback"] += 1
    return sent
