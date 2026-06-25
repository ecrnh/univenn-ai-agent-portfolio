from src.simulator.company_state import CompanyState


def trigger_incident(state: CompanyState, incident_type: str) -> CompanyState:
    """
    Starts a controlled incident so the agent can detect a real problem.
    """

    state.active_incident = incident_type
    return state


def resolve_incident(state: CompanyState) -> CompanyState:
    """
    Resolves the active incident and returns the company back to normal mode.
    """

    state.active_incident = None
    return state