from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID
from app.domain.entities.token import Token


class IAuthService(ABC):
    @abstractmethod
    def create_access_token(self, user_id: UUID, expires_minutes: Optional[int] = None) -> Token:
        pass

    @abstractmethod
    def create_refresh_token(self, user_id: UUID, expires_days: Optional[int] = None) -> Token:
        pass

    @abstractmethod
    def verify_token(self, token: str) -> Optional[dict]:
        pass

    @abstractmethod
    def decode_token(self, token: str) -> Optional[dict]:
        pass