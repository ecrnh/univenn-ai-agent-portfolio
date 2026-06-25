import asyncio

from src.simulator.company_state import company_state
from src.simulator.metrics import evolve_metrics


async def run_company_engine() -> None:
    """
    Keeps the simulated company alive in the background.
    Metrics evolve even if no user is calling the API.
    """

    while True:
        evolve_metrics(company_state)
        await asyncio.sleep(2)