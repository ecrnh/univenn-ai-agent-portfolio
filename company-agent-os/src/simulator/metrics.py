import random

from src.simulator.company_state import CompanyState

NORMAL_BASELINE = {
    "revenue": 1250.0,
    "subscriptions": 85,
    "churn_rate": 0.04,
    "trial_conversion": 0.18,
    "cac": 4.8,
    "crashes": 10,
    "active_users": 1800,
    "payment_failures": 3,
}


def evolve_metrics(state: CompanyState) -> CompanyState:
    if state.active_incident is None:
        recover_towards_baseline(state)
        apply_normal_noise(state)

    elif state.active_incident == "backend_failure":
        apply_backend_failure(state)

    normalize_state(state)
    return state


def apply_normal_noise(state: CompanyState) -> None:
    state.revenue += random.uniform(-20, 35)
    state.subscriptions += random.choice([-1, 0, 1, 2])
    state.churn_rate += random.uniform(-0.0015, 0.0015)
    state.trial_conversion += random.uniform(-0.003, 0.003)
    state.cac += random.uniform(-0.12, 0.12)
    state.crashes += random.choice([-1, 0, 1])

    state.active_users += random.choice([-10, -5, 0, 5, 10])
    state.payment_failures += random.choice([-1, 0, 1])


def apply_backend_failure(state: CompanyState) -> None:
    state.revenue -= random.uniform(45, 90)
    state.subscriptions -= random.choice([1, 2, 3])
    state.churn_rate += random.uniform(0.004, 0.01)
    state.trial_conversion -= random.uniform(0.006, 0.014)
    state.cac += random.uniform(0.2, 0.45)
    state.crashes += random.choice([4, 6, 8])

    state.active_users -= random.choice([10, 15, 20])
    state.payment_failures += random.choice([5, 8, 12])


def recover_towards_baseline(state: CompanyState) -> None:
    state.revenue += (NORMAL_BASELINE["revenue"] - state.revenue) * 0.12

    state.subscriptions += int(
        (NORMAL_BASELINE["subscriptions"] - state.subscriptions) * 0.12
    )

    state.churn_rate += (
        NORMAL_BASELINE["churn_rate"] - state.churn_rate
    ) * 0.12

    state.trial_conversion += (
        NORMAL_BASELINE["trial_conversion"] - state.trial_conversion
    ) * 0.12

    state.cac += (NORMAL_BASELINE["cac"] - state.cac) * 0.12

    state.crashes += int(
        (NORMAL_BASELINE["crashes"] - state.crashes) * 0.12
    )

    state.active_users += int(
        (NORMAL_BASELINE["active_users"] - state.active_users) * 0.12
    )

    state.payment_failures += int(
        (NORMAL_BASELINE["payment_failures"] - state.payment_failures) * 0.12
    )


def normalize_state(state: CompanyState) -> None:
    min_revenue = 650 if state.active_incident == "backend_failure" else 850

    state.revenue = round(max(state.revenue, min_revenue), 2)
    state.subscriptions = max(state.subscriptions, 20)
    state.churn_rate = round(min(max(state.churn_rate, 0.01), 0.18), 4)
    state.trial_conversion = round(min(max(state.trial_conversion, 0.05), 0.35), 4)
    state.cac = round(min(max(state.cac, 2.0), 14.0), 2)
    state.crashes = min(max(state.crashes, 0), 120)

    state.active_users = max(state.active_users, 100)
    state.payment_failures = min(max(state.payment_failures, 0), 500)