from dataclasses import dataclass
from datetime import datetime
from typing import Any, Optional


@dataclass
class DomainEvent:
    event_id: str
    event_type: str
    occurred_on: datetime
    aggregate_id: Optional[str] = None
    metadata: Optional[dict[str, Any]] = None

    def to_dict(self) -> dict:
        return {
            "event_id": self.event_id,
            "event_type": self.event_type,
            "occurred_on": self.occurred_on.isoformat(),
            "aggregate_id": self.aggregate_id,
            "metadata": self.metadata,
        }


@dataclass
class UserRegisteredEvent(DomainEvent):
    def __init__(self, user_id: str, email: str, username: str):
        super().__init__(
            event_id=f"user.registered.{user_id}",
            event_type="UserRegistered",
            occurred_on=datetime.utcnow(),
            aggregate_id=user_id,
            metadata={"email": email, "username": username}
        )