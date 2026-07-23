from typing import Any

import numpy as np


def analyze(history: list[dict]) -> dict[str, Any]:
    if len(history) < 2:
        return {
            "risk": "UNKNOWN",
            "risk_score": 0,
            "confidence": 0,
            "revenue_change_percent": None,
            "crash_change_percent": None,
            "churn_change_percent": None,
            "cac_change_percent": None,
            "trial_conversion_change_percent": None,
            "trend_type": "not_enough_data",
            "predicted_next_revenue": None,
            "root_cause": "not_enough_data",
            "signals": ["Not enough observations yet."],
            "reason": "Not enough observations yet.",
        }

    first = history[0]
    last = history[-1]
    signals = []
    risk_score = 0

    revenue_change = percent_change(first["revenue"], last["revenue"])
    crash_change = percent_change(first["crashes"], last["crashes"])
    churn_change = percent_change(first["churn_rate"], last["churn_rate"])
    cac_change = percent_change(first["cac"], last["cac"])
    trial_conversion_change = percent_change(
        first["trial_conversion"],
        last["trial_conversion"],
    )

    if revenue_change <= -20:
        risk_score += 35
        signals.append(f"Revenue dropped sharply by {revenue_change}%.")
    elif revenue_change <= -10:
        risk_score += 20
        signals.append(f"Revenue dropped by {revenue_change}%.")
    elif revenue_change <= -5:
        risk_score += 10
        signals.append(f"Revenue slightly decreased by {revenue_change}%.")

    crash_delta = last["crashes"] - first["crashes"]

    if crash_delta >= 50:
        risk_score += 30
        signals.append(f"Crashes increased severely by +{crash_delta}.")
    elif crash_delta >= 25:
        risk_score += 20
        signals.append(f"Crashes increased by +{crash_delta}.")
    elif crash_delta >= 10:
        risk_score += 10
        signals.append(f"Crashes slightly increased by +{crash_delta}.")

    if churn_change >= 100:
        risk_score += 20
        signals.append(f"Churn increased sharply by {churn_change}%.")
    elif churn_change >= 50:
        risk_score += 10
        signals.append(f"Churn increased by {churn_change}%.")

    if cac_change >= 80:
        risk_score += 10
        signals.append(f"CAC increased significantly by {cac_change}%.")
    elif cac_change >= 40:
        risk_score += 5
        signals.append(f"CAC increased by {cac_change}%.")

    if trial_conversion_change <= -40:
        risk_score += 15
        signals.append(
            f"Trial conversion dropped significantly by {trial_conversion_change}%."
        )
    elif trial_conversion_change <= -20:
        risk_score += 8
        signals.append(f"Trial conversion dropped by {trial_conversion_change}%.")

    if last.get("active_incident"):
        risk_score += 20
        signals.append(f"Active incident detected: {last['active_incident']}.")

    risk_score = min(risk_score, 100)

    if risk_score >= 70:
        risk = "HIGH"
    elif risk_score >= 40:
        risk = "MEDIUM"
    elif risk_score >= 10:
        risk = "LOW"
    else:
        risk = "HEALTHY"

    confidence = calculate_confidence(len(history), risk_score)

    if not signals:
        signals.append("No meaningful negative signals detected.")

    base_analysis = {
        "risk": risk,
        "risk_score": risk_score,
        "confidence": confidence,
        "revenue_change_percent": revenue_change,
        "crash_change_percent": crash_change,
        "churn_change_percent": churn_change,
        "cac_change_percent": cac_change,
        "trial_conversion_change_percent": trial_conversion_change,
        "signals": signals,
        "reason": " ".join(signals),
    }

    return {
        **base_analysis,
        "trend_type": detect_trend_type(history),
        "predicted_next_revenue": predict_next_revenue(history),
        "root_cause": infer_root_cause(last, base_analysis),
    }


def percent_change(start: float, end: float) -> float:
    if start == 0:
        return 0.0
    return round(((end - start) / start) * 100, 2)


def calculate_confidence(history_length: int, risk_score: int) -> int:
    data_confidence = min(history_length * 5, 70)
    signal_confidence = min(risk_score, 30)
    return min(data_confidence + signal_confidence, 100)


def detect_trend_type(history: list[dict]) -> str:
    if len(history) < 5:
        return "not_enough_data"

    revenues = [item["revenue"] for item in history[-10:]]
    x = np.arange(len(revenues))
    y = np.array(revenues)

    slope, _ = np.polyfit(x, y, 1)
    slope_percent = (slope / max(revenues[0], 1)) * 100
    latest_change = percent_change(revenues[-2], revenues[-1])

    if latest_change <= -20:
        return "sudden_drop"
    if slope_percent <= -3:
        return "fast_decline"
    if slope_percent <= -1:
        return "slow_decline"
    if slope_percent >= 3:
        return "fast_growth"
    if slope_percent >= 1:
        return "slow_growth"

    return "stable"


def predict_next_revenue(history: list[dict]) -> float | None:
    if len(history) < 5:
        return None

    revenues = [item["revenue"] for item in history[-10:]]
    x = np.arange(len(revenues))
    y = np.array(revenues)

    slope, intercept = np.polyfit(x, y, 1)
    next_x = len(revenues)
    prediction = slope * next_x + intercept

    return round(max(prediction, 0), 2)


def infer_root_cause(last: dict, analysis: dict) -> str:
    signals = analysis["signals"]

    if last.get("active_incident") == "backend_failure":
        return "backend_failure_likely"
    if any("Crashes increased" in signal for signal in signals):
        return "technical_instability_likely"
    if any("Trial conversion dropped" in signal for signal in signals):
        return "onboarding_or_paywall_issue_likely"
    if any("CAC increased" in signal for signal in signals):
        return "paid_acquisition_efficiency_issue_likely"

    return "no_clear_root_cause"