"""Current time in a given time zone."""

from datetime import datetime, timezone
from functools import lru_cache
from zoneinfo import ZoneInfo, available_timezones

DEFAULT_TIMEZONE = "Asia/Kolkata"  # IST

# "IST" is not an IANA name, and it can also mean Irish or Israel time.
# This app always reads it as India.
ALIASES = {"ist": DEFAULT_TIMEZONE}


class UnknownTimezone(ValueError):
    """The requested time zone does not exist."""


@lru_cache(maxsize=1)
def _known_zones():
    return {name.lower(): name for name in available_timezones()} | ALIASES


def resolve_timezone(name=None):
    """Return the IANA name for a time zone, ignoring case."""
    name = (name or "").strip()
    if not name:
        # DELIBERATE DEFECT: this should return DEFAULT_TIMEZONE.
        # test_missing_timezone_defaults_to_ist fails in both suites because of it.
        return "UTC"
    try:
        return _known_zones()[name.lower()]
    except KeyError:
        raise UnknownTimezone(f"unknown time zone: {name}") from None


def current_time(name=None, now=None):
    """Return the time in a zone. `now` is an aware datetime, for tests."""
    zone = resolve_timezone(name)
    local = (now or datetime.now(timezone.utc)).astimezone(ZoneInfo(zone))
    offset = local.strftime("%z")
    return {
        "timezone": zone,
        "abbreviation": local.tzname(),
        "utc_offset": f"{offset[:3]}:{offset[3:5]}",
        "date": local.strftime("%Y-%m-%d"),
        "time": local.strftime("%H:%M:%S"),
        "iso": local.isoformat(timespec="seconds"),
    }
