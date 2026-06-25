import asyncio

from fastapi import FastAPI

from src.simulator.company_state import company_state
from src.simulator.engine import run_company_engine
from src.simulator.incidents import resolve_incident, trigger_incident

app = FastAPI(title="Company Simulator API")


@app.on_event("startup")
async def start_company_engine() -> None:
    asyncio.create_task(run_company_engine())


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok"}


@app.get("/metrics")
def get_metrics() -> dict:
    return company_state.to_dict()


@app.post("/incident/{incident_type}")
def start_incident(incident_type: str) -> dict:
    trigger_incident(company_state, incident_type)
    return {
        "status": "incident_started",
        "incident_type": incident_type,
        "metrics": company_state.to_dict(),
    }


@app.post("/incident/resolve/current")
def stop_incident() -> dict:
    resolve_incident(company_state)
    return {
        "status": "incident_resolved",
        "metrics": company_state.to_dict(),
    }