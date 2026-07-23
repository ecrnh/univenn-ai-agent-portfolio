from typing import Any


def generate_report(
    latest: dict[str, Any],
    analysis: dict[str, Any],
    decision: dict[str, Any],
) -> str:

    report = f"""
🤖 COMPANY AGENT REPORT

Current Revenue:
${latest["revenue"]}

Subscriptions:
{latest["subscriptions"]}

Crash Count:
{latest["crashes"]}

Risk Level:
{analysis["risk"]}

Revenue Change:
{analysis.get("revenue_change_percent", "N/A")}%

Reason:
{analysis["reason"]}

Recommended Action:
{decision["action"]}

Priority:
{decision["priority"]}

Human Approval Required:
{decision["requires_human_approval"]}

Message:
{decision["message"]}
"""

    return report