# Domain ports (interfaces)
from app.domain.ports.user_repository import IUserRepository
from app.domain.ports.auth_service import IAuthService

__all__ = ["IUserRepository", "IAuthService"]