from datetime import datetime, timezone

import pytest

from app.clock import UnknownTimezone, current_time, resolve_timezone

# 20:00 UTC is already the next day in India.
WINTER = datetime(2026, 1, 15, 20, 0, tzinfo=timezone.utc)
SUMMER = datetime(2026, 7, 15, 20, 0, tzinfo=timezone.utc)


@pytest.mark.parametrize("missing", [None, "", "   "])
def test_missing_timezone_defaults_to_ist(missing):
    # Fails while the deliberate defect in resolve_timezone is in place.
    assert resolve_timezone(missing) == "Asia/Kolkata"


@pytest.mark.parametrize("given, expected", [
    ("IST", "Asia/Kolkata"),
    ("ist", "Asia/Kolkata"),
    ("UTC", "UTC"),
    ("europe/london", "Europe/London"),
    ("  Asia/Tokyo ", "Asia/Tokyo"),
])
def test_resolves_names(given, expected):
    assert resolve_timezone(given) == expected


@pytest.mark.parametrize("bad", ["Mars/Base", "../etc/passwd", "Asia"])
def test_unknown_timezone_is_rejected(bad):
    with pytest.raises(UnknownTimezone):
        resolve_timezone(bad)


def test_ist_time_crosses_midnight():
    assert current_time("IST", now=WINTER) == {
        "timezone": "Asia/Kolkata",
        "abbreviation": "IST",
        "utc_offset": "+05:30",
        "date": "2026-01-16",
        "time": "01:30:00",
        "iso": "2026-01-16T01:30:00+05:30",
    }


@pytest.mark.parametrize("now, time, offset", [
    (WINTER, "15:00:00", "-05:00"),
    (SUMMER, "16:00:00", "-04:00"),
])
def test_daylight_saving(now, time, offset):
    result = current_time("America/New_York", now=now)
    assert (result["time"], result["utc_offset"]) == (time, offset)
