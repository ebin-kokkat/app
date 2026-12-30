import pytest

from app.main import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def test_health(client):
    assert client.get("/health").json == {"status": "ok"}


def test_page_shows_requested_zone(client):
    response = client.get("/?tz=Asia/Tokyo")
    assert response.status_code == 200
    assert "Asia/Tokyo (UTC+09:00)" in response.text


def test_page_escapes_bad_input(client):
    response = client.get("/", query_string={"tz": "<script>"})
    assert response.status_code == 400
    assert "<script>" not in response.text


def test_api_rejects_unknown_zone(client):
    response = client.get("/api/time?tz=Mars/Base")
    assert response.status_code == 400
    assert response.json == {"error": "unknown time zone: Mars/Base"}
