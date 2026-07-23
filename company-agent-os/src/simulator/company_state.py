from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class CompanyState:
    revenue: float = 1250.0
    subscriptions: int = 85
    churn_rate: float = 0.04
    trial_conversion: float = 0.18
    cac: float = 4.8

    active_users: int = 1800
    payment_failures: int = 3

    crashes: int = 10

    active_incident: str | None = None
    updated_at: str = datetime.now().isoformat()

    def to_dict(self) -> dict:
        self.updated_at = datetime.now().isoformat()
        return asdict(self)


company_state = CompanyState()