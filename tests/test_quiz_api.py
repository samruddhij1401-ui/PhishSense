from app import create_app


def test_quiz_api_success():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/quiz/submit",
        json={
            "score": 4,
            "total_questions": 5
        }
    )

    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "success"
    assert data["message"] == "Quiz result saved."
    assert isinstance(data["quiz_id"], int)
def test_quiz_api_negative_score():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/quiz/submit",
        json={
            "score": -1,
            "total_questions": 5
        }
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_quiz_result"
def test_quiz_api_score_greater_than_total():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/quiz/submit",
        json={
            "score": 6,
            "total_questions": 5
        }
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_quiz_result" 
def test_quiz_api_zero_total_questions():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/quiz/submit",
        json={
            "score": 0,
            "total_questions": 0
        }
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_quiz_result"    
def test_quiz_api_missing_data():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/quiz/submit",
        json={}
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_quiz_result"
def test_quiz_api_string_score():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/quiz/submit",
        json={
            "score": "4",
            "total_questions": 5
        }
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_quiz_result"  
def test_quiz_api_without_json():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post("/api/quiz/submit")

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_quiz_result"
def test_quiz_api_boolean_score():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/quiz/submit",
        json={
            "score": True,
            "total_questions": 5
        }
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_quiz_result" 
def test_quiz_api_boolean_total_questions():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.post(
        "/api/quiz/submit",
        json={
            "score": 1,
            "total_questions": True
        }
    )

    data = response.get_json()

    assert response.status_code == 400
    assert data["status"] == "error"
    assert data["error"]["code"] == "invalid_quiz_result"