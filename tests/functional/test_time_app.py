"""Tests that call the running app over HTTP."""

from datetime import datetime, timedelta, timezone

import pytest
import requests


def test_missing_timezone_defaults_to_ist(base_url):
    # Fails while the deliberate defect in app/clock.py is in place.
    body = requests.get(f"{base_url}/api/time", timeout=5).json()
    assert body["timezone"] == "Asia/Kolkata"
    assert body["utc_offset"] == "+05:30"


@pytest.mark.parametrize("name, offset", [
    ("IST", timedelta(hours=5, minutes=30)),
    ("UTC", timedelta(0)),
    ("Asia/Tokyo", timedelta(hours=9)),
])
def test_returns_current_time_in_zone(base_url, name, offset):
    response = requests.get(f"{base_url}/api/time", params={"tz": name}, timeout=5)
    assert response.status_code == 200
    returned = datetime.fromisoformat(response.json()["iso"])
    assert returned.utcoffset() == offset
    assert abs(datetime.now(timezone.utc) - returned) < timedelta(seconds=10)


def test_page_shows_requested_zone(base_url):
    response = requests.get(base_url, params={"tz": "IST"}, timeout=5)
    assert response.status_code == 200
    assert "Asia/Kolkata (UTC+05:30)" in response.text


def test_unknown_timezone_is_an_error(base_url):
    response = requests.get(f"{base_url}/api/time", params={"tz": "Mars/Base"}, timeout=5)
    assert response.status_code == 400
    assert "Mars/Base" in response.json()["error"]
