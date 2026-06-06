from dataclasses import dataclass
from app.domain.entities.user import User
from app.domain.entities.token import Token
from app.domain.ports.user_repository import IUserRepository
from app.domain.ports.auth_service import IAuthService


@dataclass
class LoginRequest:
    email: str
    password: str


@dataclass
class LoginResponse:
    user: dict
    tokens: dict


class LoginUserUseCase:
    def __init__(self, user_repository: IUserRepository, auth_service: IAuthService):
        self.user_repository = user_repository
        self.auth_service = auth_service

    async def execute(self, request: LoginRequest) -> LoginResponse:
        user = await self.user_repository.get_by_email(request.email)
        if not user:
            raise ValueError("Invalid credentials")

        if not user.verify_password(request.password, user.hashed_password):
            raise ValueError("Invalid credentials")

        if not user.is_active:
            raise ValueError("User account is inactive")

        access_token = self.auth_service.create_access_token(user.id)
        refresh_token = self.auth_service.create_refresh_token(user.id)

        return LoginResponse(
            user=user.to_dict(),
            tokens={
                "access_token": access_token.access_token,
                "refresh_token": refresh_token.refresh_token,
                "token_type": "bearer"
            }
        )