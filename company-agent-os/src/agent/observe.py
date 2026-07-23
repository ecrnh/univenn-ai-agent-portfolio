import json
from pathlib import Path

import requests


METRICS_URL = "http://127.0.0.1:8000/metrics"
BASE_DIR = Path(__file__).resolve().parents[2]
HISTORY_PATH = BASE_DIR / "data" / "metrics_history.json"


def observe_metrics() -> dict:
    response = requests.get(METRICS_URL, timeout=5)
    response.raise_for_status()

    metrics = response.json()
    save_observation(metrics)

    return metrics


def save_observation(metrics: dict) -> None:
    history = load_history()
    history.append(metrics)

    with open(HISTORY_PATH, "w", encoding="utf-8") as file:
        json.dump(history[-20:], file, indent=2)


def load_history() -> list[dict]:
    if not HISTORY_PATH.exists():
        return []

    with open(HISTORY_PATH, "r", encoding="utf-8") as file:
        return json.load(file)