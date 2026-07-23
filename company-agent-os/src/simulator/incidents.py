from src.simulator.company_state import CompanyState


def trigger_incident(state: CompanyState, incident_type: str) -> CompanyState:

    state.active_incident = incident_type

    if incident_type == "backend_failure":
        state.revenue = 650
        state.payment_failures = 85
        state.crashes = 520

    return state


def resolve_incident(state: CompanyState) -> CompanyState:

    state.active_incident = None

    state.revenue = 1250
    state.payment_failures = 3
    state.crashes = 10

    return state