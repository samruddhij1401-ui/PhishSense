from flask import Blueprint, jsonify, request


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

    return jsonify(
        {
            "status": "success",
            "risk_level": "low",
            "indicators": [],
            "explanation": "Placeholder analysis result.",
        }
    )
