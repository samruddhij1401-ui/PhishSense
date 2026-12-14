"""Simple, transparent rule-based message analysis."""

import re


# Each pattern is intentionally readable so that the rules remain easy to
# inspect and understand.
URGENCY_PATTERNS = (
    r"\burgent(?:ly)?\b",
    r"\bimmediately\b",
    r"\bact now\b",
    r"\bfinal notice\b",
    r"\blast warning\b",
    r"\baccount (?:has been |is )?(?:suspended|blocked|closed)\b",
    r"\b(?:legal action|police|arrest)\b",
)

PRIZE_PATTERNS = (
    r"\b(?:you(?:'ve| have)?|you are) (?:won|winner|selected)\b",
    r"\b(?:congratulations|winner|prize|reward|lottery)\b",
    r"\b(?:cash prize|gift card|free money|inheritance)\b",
    r"\bclaim (?:your|the) (?:prize|reward|gift)\b",
)

SENSITIVE_INFO_PATTERNS = (
    r"\b(?:password|passcode|pin|otp)\b",
    r"\b(?:one[- ]time password|security code|cvv)\b",
    r"\b(?:bank details|account number)\b",
)

LINK_PATTERNS = (
    r"https?://",
    r"\bwww\.",
    r"\b(?:click|tap|open|visit|follow)\b.{0,20}\b(?:link|here|url)\b",
    r"\b(?:link|url)\b.{0,20}\b(?:click|tap|open|visit|follow)\b",
)

INDICATOR_NAMES = {
    "urgency": "Urgency or threats",
    "prize": "Unexpected prizes or rewards",
    "sensitive_info": "Requests for sensitive information",
    "link": "Suspicious links or pressure to click",
}


def _matches_any(text: str, patterns: tuple[str, ...]) -> bool:
    """Return whether any transparent regex pattern matches the text."""
    return any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in patterns)


def analyze_message(message: str) -> dict:
    """Analyze a message using simple warning-sign rules.

    The result is an educational warning, not a determination that a message
    is safe or fraudulent.
    """
    if not isinstance(message, str) or not message.strip():
        return {
            "risk_level": "low",
            "indicators": [],
            "explanation": (
                "No analysis could be performed because a non-empty text "
                "message was not provided."
            ),
        }

    text = message.strip()
    matches = {
        "urgency": _matches_any(text, URGENCY_PATTERNS),
        "prize": _matches_any(text, PRIZE_PATTERNS),
        "sensitive_info": _matches_any(text, SENSITIVE_INFO_PATTERNS),
        "link": _matches_any(text, LINK_PATTERNS),
    }

    indicators = [
        INDICATOR_NAMES[name] for name, found in matches.items() if found
    ]

    # More matched categories means more warning signs. This is a simple
    # score: no matches is low, one category is suspicious, and two or more
    # categories are high.
    if len(indicators) >= 2:
        risk_level = "high"
        explanation = (
            "Multiple warning-sign categories were found. This may indicate "
            "a risky message, but it does not prove that the message is "
            "fraudulent."
        )
    elif len(indicators) == 1:
        risk_level = "suspicious"
        explanation = (
            "One warning sign was found. Treat the message cautiously and "
            "verify it through a trusted channel; this does not prove the "
            "message is fraudulent."
        )
    else:
        risk_level = "low"
        explanation = (
            "No common warning signs were found by these simple rules. "
            "This is not a guarantee that the message is safe."
        )

    return {
        "risk_level": risk_level,
        "indicators": indicators,
        "explanation": explanation,
    }