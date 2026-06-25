import random

from src.simulator.company_state import CompanyState


def evolve_metrics(state: CompanyState) -> CompanyState:
    """
    Simulates normal business movement.
    This makes the company feel alive instead of returning static data.
    """

    if state.active_incident is None:
        state.revenue += random.uniform(-25, 35)
        state.subscriptions += random.choice([-1, 0, 1, 2])
        state.churn_rate += random.uniform(-0.002, 0.002)
        state.trial_conversion += random.uniform(-0.004, 0.004)
        state.cac += random.uniform(-0.15, 0.15)
        state.crashes += random.choice([-1, 0, 1])

    elif state.active_incident == "backend_failure":
        state.revenue -= random.uniform(60, 120)
        state.subscriptions -= random.choice([2, 3, 4])
        state.churn_rate += random.uniform(0.005, 0.015)
        state.trial_conversion -= random.uniform(0.01, 0.02)
        state.cac += random.uniform(0.3, 0.7)
        state.crashes += random.choice([5, 8, 10])

    state.revenue = max(round(state.revenue, 2), 0)
    state.subscriptions = max(state.subscriptions, 0)
    state.churn_rate = round(min(max(state.churn_rate, 0), 1), 4)
    state.trial_conversion = round(min(max(state.trial_conversion, 0), 1), 4)
    state.cac = round(max(state.cac, 0), 2)
    state.crashes = max(state.crashes, 0)

    return state