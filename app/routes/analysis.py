from app.services.database import save_analysis

from flask import Blueprint, jsonify, request

from app.services.analyzer import analyze_message as analyze_text_message


analysis_bp = Blueprint("analysis", __name__)


@analysis_bp.route("/api/analyze", methods=["POST"])
def analyze_message():
    data = request.get_json(silent=True)
    message = data.get("message") if isinstance(data, dict) else None

    if not isinstance(message, str) or not message.strip():
        return (
            jsonify(
                {
                    "status": "error",
                    "error": {
                        "code": "invalid_message",
                        "message": "A non-empty message is required.",
                    },
                }
            ),
            400,
        )

    analysis = analyze_text_message(message)
    save_analysis(analysis, len(message))

    return jsonify(
        {
            "status": "success",
            "risk_level": analysis["risk_level"],
            "indicators": analysis["indicators"],
            "explanation": analysis["explanation"],
        }
    )
