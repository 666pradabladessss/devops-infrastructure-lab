from app import app


def test_redis():
    client = app.test_client()
    response = client.get("/redis")

    assert response.status_code == 200
    assert response.get_json() == {"redis": "ok"}
