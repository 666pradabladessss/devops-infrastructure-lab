from app import app


def test_database():
    client = app.test_client()
    response = client.get("/db")

    assert response.status_code == 200
    assert response.get_json() == {"postgres": "ok"}
