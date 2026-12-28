
from flask import Blueprint, jsonify
from collections import Counter, defaultdict

from app.services.database import (
    get_analysis_history,
    get_quiz_history
)


progress_bp = Blueprint("progress", __name__)


@progress_bp.route("/api/progress", methods=["GET"])
def get_progress():

    # 1. Retrieve records from the database
    analysis_history = get_analysis_history()
    quiz_history = get_quiz_history()


    # ==========================================
    # 2. CALCULATE MESSAGE STATISTICS
    # ==========================================

    total_messages = len(analysis_history)

    suspicious_messages = sum(
        1 for item in analysis_history
        if item["risk_level"] == "suspicious"
    )

    high_risk_messages = sum(
        1 for item in analysis_history
        if item["risk_level"] == "high"
    )


    # ==========================================
    # 3. CALCULATE QUIZ STATISTICS
    # ==========================================

    total_quizzes = len(quiz_history)

    if total_quizzes > 0:
        average_score = sum(
            (item["score"] / item["total_questions"]) * 100
            for item in quiz_history
        ) / total_quizzes
    else:
        average_score = 0


    # ==========================================
    # 4. PREPARE RECENT ACTIVITY
    # ==========================================

    recent_analysis = [
        {
            "risk_level": item["risk_level"],
            "indicators": item["indicators"],
            "created_at": item["created_at"]
        }
        for item in analysis_history[:5]
    ]

    recent_quizzes = quiz_history[:5]


    # ==========================================
    # 5. GRAPH 1 - ANALYSIS ACTIVITY
    # ==========================================

    activity_counts = defaultdict(int)

    for item in analysis_history:

        # Extract the date from the saved timestamp
        date = item["created_at"][:10]

        activity_counts[date] += 1

    analysis_activity = [
        {
            "date": date,
            "count": count
        }
        for date, count in sorted(activity_counts.items())
    ]


    # ==========================================
    # 6. GRAPH 2 - RISK DISTRIBUTION
    # ==========================================

    risk_counts = {
        "low": 0,
        "suspicious": 0,
        "high": 0
    }

    for item in analysis_history:

        risk_level = item["risk_level"]

        if risk_level in risk_counts:
            risk_counts[risk_level] += 1

    risk_distribution = [
        {
            "risk_level": risk_level,
            "count": count
        }
        for risk_level, count in risk_counts.items()
    ]


    # ==========================================
    # 7. GRAPH 3 - COMMON WARNING SIGNS
    # ==========================================

    indicator_counts = Counter()

    for item in analysis_history:

        for indicator in item["indicators"]:
            indicator_counts[indicator] += 1

    common_warning_signs = [
        {
            "indicator": indicator,
            "count": count
        }
        for indicator, count in indicator_counts.most_common()
    ]


    # ==========================================
    # 8. RETURN ALL DASHBOARD DATA
    # ==========================================

    return jsonify({

        "status": "success",

        "statistics": {
            "total_messages": total_messages,
            "suspicious_messages": suspicious_messages,
            "high_risk_messages": high_risk_messages,
            "total_quizzes": total_quizzes,
            "average_quiz_score": round(average_score, 2)
        },

        "recent_analysis": recent_analysis,

        "recent_quizzes": recent_quizzes,

        "graph_data": {
            "analysis_activity": analysis_activity,
            "risk_distribution": risk_distribution,
            "common_warning_signs": common_warning_signs
        }

    })
