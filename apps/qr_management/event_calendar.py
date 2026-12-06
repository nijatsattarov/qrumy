"""Event QR codes: times, "add to calendar" links and iCalendar data.

An event payload stores local date-times ("2026-12-20T18:00") plus an IANA time zone, so
the organizer types the time as it is on the venue's clock. Everything sent to calendars
is converted to UTC.
"""

from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from urllib.parse import urlencode
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

LOCAL_FORMAT = "%Y-%m-%dT%H:%M"
DEFAULT_TZ = "Asia/Baku"
DEFAULT_LENGTH = timedelta(hours=1)
# Common zones first; any valid IANA name stored in a payload still works.
TIMEZONES = [
    "Asia/Baku", "Europe/Istanbul", "Europe/Moscow", "Europe/Berlin", "Europe/London",
    "Europe/Paris", "Europe/Kyiv", "Asia/Tbilisi", "Asia/Yerevan", "Asia/Tehran",
    "Asia/Dubai", "Asia/Almaty", "Asia/Tashkent", "Asia/Kolkata", "Asia/Karachi",
    "Asia/Riyadh", "Asia/Shanghai", "Asia/Singapore", "Asia/Tokyo", "Australia/Sydney",
    "Africa/Cairo", "Africa/Lagos", "America/New_York", "America/Chicago",
    "America/Denver", "America/Los_Angeles", "America/Toronto", "America/Sao_Paulo",
    "America/Mexico_City", "UTC",
]


def zone(name: str) -> ZoneInfo:
    try:
        return ZoneInfo(name or DEFAULT_TZ)
    except (ZoneInfoNotFoundError, ValueError):
        return ZoneInfo(DEFAULT_TZ)


def parse_local(value: str) -> datetime | None:
    try:
        return datetime.strptime((value or "")[:16], LOCAL_FORMAT)
    except ValueError:
        return None


@dataclass(frozen=True)
class EventTimes:
    start: datetime  # aware, in the event's zone
    end: datetime

    @property
    def start_utc(self) -> datetime:
        return self.start.astimezone(UTC)

    @property
    def end_utc(self) -> datetime:
        return self.end.astimezone(UTC)

    @property
    def same_day(self) -> bool:
        return self.start.date() == self.end.date()


def times(p: dict) -> EventTimes | None:
    start = parse_local(p.get("starts_at", ""))
    if start is None:
        return None
    tz = zone(p.get("timezone", ""))
    start = start.replace(tzinfo=tz)
    end = parse_local(p.get("ends_at", ""))
    end = end.replace(tzinfo=tz) if end else None
    if end is None or end <= start:
        end = start + DEFAULT_LENGTH
    return EventTimes(start, end)


def location(p: dict) -> str:
    return ", ".join(x for x in (p.get("venue"), p.get("address")) if x) or \
        p.get("online_url", "")


def _stamp(dt: datetime) -> str:
    return dt.astimezone(UTC).strftime("%Y%m%dT%H%M%SZ")


def _escape(text: str) -> str:
    return (str(text or "").replace("\\", "\\\\").replace(";", r"\;").replace(",", r"\,")
            .replace("\r\n", r"\n").replace("\n", r"\n"))


def _description(p: dict, page_url: str = "") -> str:
    parts = [p.get("description", "")]
    if p.get("online_url"):
        parts.append(p["online_url"])
    if page_url:
        parts.append(page_url)
    return "\n\n".join(x for x in parts if x)


def vevent(p: dict) -> str:
    """Compact VEVENT for a *static* QR code; phone cameras offer "Add to calendar"."""
    t = times(p)
    if t is None:
        return ""
    lines = ["BEGIN:VEVENT", f"SUMMARY:{_escape(p.get('title', ''))}",
             f"DTSTART:{_stamp(t.start)}", f"DTEND:{_stamp(t.end)}"]
    if loc := location(p):
        lines.append(f"LOCATION:{_escape(loc)}")
    if desc := _description(p):
        lines.append(f"DESCRIPTION:{_escape(desc[:300])}")
    lines.append("END:VEVENT")
    return "\n".join(lines)


def _fold(line: str) -> str:
    """RFC 5545 line folding at 75 octets."""
    out, current = [], b""
    for ch in line:
        b = ch.encode("utf-8")
        if len(current) + len(b) > (75 if not out else 74):
            out.append(current.decode("utf-8"))
            current = b""
        current += b
    out.append(current.decode("utf-8"))
    return "\r\n ".join(out)


def ics(p: dict, *, uid: str, page_url: str = "") -> str:
    """A complete .ics file (Apple Calendar, Outlook, any calendar app)."""
    t = times(p)
    if t is None:
        return ""
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Qrumy//Event QR//EN",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH", "BEGIN:VEVENT", f"UID:{uid}",
             f"DTSTAMP:{_stamp(datetime.now(UTC))}", f"DTSTART:{_stamp(t.start)}",
             f"DTEND:{_stamp(t.end)}", f"SUMMARY:{_escape(p.get('title', ''))}"]
    if loc := location(p):
        lines.append(f"LOCATION:{_escape(loc)}")
    if desc := _description(p, page_url):
        lines.append(f"DESCRIPTION:{_escape(desc)}")
    if page_url:
        lines.append(f"URL:{page_url}")
    lines += ["BEGIN:VALARM", "ACTION:DISPLAY", "DESCRIPTION:Reminder", "TRIGGER:-PT1H",
              "END:VALARM", "END:VEVENT", "END:VCALENDAR"]
    return "\r\n".join(_fold(line) for line in lines) + "\r\n"


def google_url(p: dict, page_url: str = "") -> str:
    t = times(p)
    if t is None:
        return ""
    return "https://calendar.google.com/calendar/render?" + urlencode({
        "action": "TEMPLATE", "text": p.get("title", ""),
        "dates": f"{_stamp(t.start)}/{_stamp(t.end)}",
        "details": _description(p, page_url)[:1500], "location": location(p)})


def outlook_url(p: dict, page_url: str = "") -> str:
    t = times(p)
    if t is None:
        return ""
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    return "https://outlook.live.com/calendar/0/deeplink/compose?" + urlencode({
        "path": "/calendar/action/compose", "rru": "addevent", "subject": p.get("title", ""),
        "startdt": t.start_utc.strftime(fmt), "enddt": t.end_utc.strftime(fmt),
        "body": _description(p, page_url)[:1500], "location": location(p)})


def state(p: dict, now: datetime | None = None) -> str:
    """"upcoming", "live" or "ended"."""
    t = times(p)
    if t is None:
        return "upcoming"
    now = now or datetime.now(UTC)
    if now < t.start:
        return "upcoming"
    return "live" if now < t.end else "ended"
