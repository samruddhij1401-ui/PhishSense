
from app.services.analyzer import analyze_message


def test_empty_message():
    result = analyze_message("")

    assert result["risk_level"] == "low"
    assert result["indicators"] == []


def test_normal_message():
    result = analyze_message("Hello, how are you today?")

    assert result["risk_level"] == "low"
    assert result["indicators"] == []


def test_urgency_message():
    result = analyze_message("Urgent! Act now to avoid account suspension.")

    assert result["risk_level"] == "suspicious"
    assert "Urgency or threats" in result["indicators"]


def test_sensitive_information_message():
    result = analyze_message("Please share your OTP.")

    assert result["risk_level"] == "suspicious"
    assert "Requests for sensitive information" in result["indicators"]


def test_multiple_warning_signs():
    result = analyze_message(
        "Urgent! You have won a prize. Click this link and share your OTP."
    )

    assert result["risk_level"] == "high"
    assert len(result["indicators"]) >= 2

def test_spaces_only_message():
    result = analyze_message("     ")

    assert result["risk_level"] == "low"
    assert result["indicators"] == []


def test_uppercase_urgency_message():
    result = analyze_message("URGENT! ACT NOW!")

    assert result["risk_level"] == "suspicious"
    assert "Urgency or threats" in result["indicators"]


def test_suspicious_link():
    result = analyze_message("Please click this link: https://example.com")

    assert result["risk_level"] == "suspicious"
    assert "Suspicious links or pressure to click" in result["indicators"]


def test_none_input():
    result = analyze_message(None)

    assert result["risk_level"] == "low"
    assert result["indicators"] == []
