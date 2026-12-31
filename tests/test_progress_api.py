from app import create_app


def test_progress_api_success():
    app = create_app()
    app.config["TESTING"] = True

    client = app.test_client()

    response = client.get("/api/progress")

    data = response.get_json()

    assert response.status_code == 200
    assert data["status"] == "success"

    assert "statistics" in data
    assert "recent_analysis" in data
    assert "recent_quizzes" in data
    assert "graph_data" in data

def test_progress_api_statistics_structure():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/api/progress")
    data = response.get_json()

    statistics = data["statistics"]

    expected_keys = [
        "total_messages",
        "suspicious_messages",
        "high_risk_messages",
        "total_quizzes",
        "average_quiz_score"
    ]

    for key in expected_keys:
        assert key in statistics

    assert isinstance(statistics["total_messages"], int)
    assert isinstance(statistics["average_quiz_score"], (int, float))


def test_progress_api_risk_distribution():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/api/progress")
    data = response.get_json()

    risk_distribution = data["graph_data"]["risk_distribution"]

    assert isinstance(risk_distribution, list)

    risk_levels = [
        item["risk_level"] for item in risk_distribution
    ]

    assert "low" in risk_levels
    assert "suspicious" in risk_levels
    assert "high" in risk_levels

    for item in risk_distribution:
        assert isinstance(item["count"], int)


def test_progress_api_analysis_activity():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/api/progress")
    data = response.get_json()

    activity = data["graph_data"]["analysis_activity"]

    assert isinstance(activity, list)

    for item in activity:
        assert "date" in item
        assert "count" in item
        assert isinstance(item["date"], str)
        assert isinstance(item["count"], int)


def test_progress_api_common_warning_signs():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/api/progress")
    data = response.get_json()

    warning_signs = data["graph_data"]["common_warning_signs"]

    assert isinstance(warning_signs, list)

    for item in warning_signs:
        assert "indicator" in item
        assert "count" in item
        assert isinstance(item["indicator"], str)
        assert isinstance(item["count"], int)


def test_progress_api_recent_activity_limit():
    app = create_app()
    app.config["TESTING"] = True
    client = app.test_client()

    response = client.get("/api/progress")
    data = response.get_json()

    assert len(data["recent_analysis"]) <= 5
    assert len(data["recent_quizzes"]) <= 5
