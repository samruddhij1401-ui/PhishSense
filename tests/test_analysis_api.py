
from app import create_app


def test_analyze_api_success():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/analyze",
        json={"message": "URGENT! Please act now!"}
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "success"
    assert data["risk_level"] == "suspicious"
    assert "Urgency or threats" in data["indicators"]


def test_analyze_api_empty_message():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/analyze",
        json={"message": ""}
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_message"


def test_analyze_api_missing_message():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/analyze",
        json={}
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["error"]["code"] == "invalid_message"
def test_analyze_api_without_json():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post("/api/analyze")

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_message"

def test_analyze_api_none_message():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/analyze",
        json={"message": None}
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_message"

def test_analyze_api_numeric_message():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/analyze",
        json={"message": 12345}
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_message"
