
from flask import Blueprint, jsonify, request

from app.services.database import save_quiz_result


quiz_bp = Blueprint("quiz", __name__)


@quiz_bp.route("/api/quiz/submit", methods=["POST"])
def submit_quiz():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        data = {}

    score = data.get("score")
    total_questions = data.get("total_questions")

    # Validate the submitted values
    if (
        isinstance(score, bool)
        or not isinstance(score, int)
        or isinstance(total_questions, bool)
        or not isinstance(total_questions, int)
        or total_questions <= 0
        or score < 0
        or score > total_questions
    ):
        return jsonify({
            "status": "error",
            "error": {
                "code": "invalid_quiz_result",
                "message": "A valid quiz score is required."
            }
        }), 400

    # Save the quiz result in SQLite
    quiz_id = save_quiz_result(score, total_questions)

    return jsonify({
        "status": "success",
        "message": "Quiz result saved.",
        "quiz_id": quiz_id
    }), 200
