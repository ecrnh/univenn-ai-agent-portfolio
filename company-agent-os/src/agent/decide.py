from typing import Any


def decide(analysis: dict[str, Any]) -> dict[str, Any]:
    """
    Decide the next action based on the analysis.
    """

    risk = analysis["risk"]

    # Not enough data yet
    if risk == "UNKNOWN":
        return {
            "action": "COLLECT_MORE_DATA",
            "requires_human_approval": False,
            "priority": "LOW",
            "message": (
                "⏳ Not enough observations yet.\n"
                "Recommendation: Continue collecting metrics before making a decision."
            )
        }

    # Critical situation
    elif risk == "HIGH":
        return {
            "action": "OPEN_INVESTIGATION",
            "requires_human_approval": True,
            "priority": "HIGH",
            "message": (
                "🚨 Critical revenue anomaly detected.\n"
                "Recommendation: Open an investigation immediately.\n"
                "Human approval required before execution."
            )
        }

    # Warning
    elif risk == "MEDIUM":
        return {
            "action": "MONITOR_CLOSELY",
            "requires_human_approval": False,
            "priority": "MEDIUM",
            "message": (
                "⚠️ Revenue trend is deteriorating.\n"
                "Recommendation: Monitor metrics closely."
            )
        }

    # Small decline
    elif risk == "LOW":
        return {
            "action": "KEEP_OBSERVING",
            "requires_human_approval": False,
            "priority": "LOW",
            "message": (
                "👀 Small changes detected.\n"
                "Recommendation: Keep observing the metrics."
            )
        }

    # Everything is healthy
    else:
        return {
            "action": "NO_ACTION",
            "requires_human_approval": False,
            "priority": "LOW",
            "message": (
                "✅ Company metrics are healthy."
            )
        }