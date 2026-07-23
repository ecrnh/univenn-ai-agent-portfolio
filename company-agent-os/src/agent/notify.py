from typing import Any

import requests


N8N_WEBHOOK_URL = "http://localhost:5678/webhook/company-agentbumu"


def send_to_n8n(
    latest: dict[str, Any],
    analysis: dict[str, Any],
    decision: dict[str, Any],
    report: str,
) -> None:
    payload = {
        "latest": latest,
        "analysis": analysis,
        "decision": decision,
        "report": report,
    }

    try:
        response = requests.post(N8N_WEBHOOK_URL, json=payload, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"⚠️  Failed to send to n8n: {e}")