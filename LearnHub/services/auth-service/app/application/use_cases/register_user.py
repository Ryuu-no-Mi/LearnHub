from dataclasses import dataclass
from uuid import UUID
from app.domain.entities.user import User
from app.domain.entities.token import Token
from app.domain.ports.user_repository import IUserRepository
from app.domain.ports.auth_service import IAuthService
from app.domain.events.domain_event import UserRegisteredEvent


@dataclass
class RegisterUserRequest:
    email: str
    username: str
    password: str


@dataclass
class RegisterUserResponse:
    user: dict
    tokens: dict


class RegisterUserUseCase:
    def __init__(self, user_repository: IUserRepository, auth_service: IAuthService):
        self.user_repository = user_repository
        self.auth_service = auth_service

    async def execute(self, request: RegisterUserRequest) -> RegisterUserResponse:
        existing_email = await self.user_repository.get_by_email(request.email)
        if existing_email:
            raise ValueError("Email already registered")

        existing_username = await self.user_repository.get_by_username(request.username)
        if existing_username:
            raise ValueError("Username already taken")

        user = User(
            email=request.email,
            username=request.username,
            hashed_password=""
        )
        user.hashed_password = user.hash_password(request.password)

        created_user = await self.user_repository.create(user)

        access_token = self.auth_service.create_access_token(created_user.id)
        refresh_token = self.auth_service.create_refresh_token(created_user.id)

        event = UserRegisteredEvent(
            user_id=str(created_user.id),
            email=created_user.email,
            username=created_user.username
        )

        return RegisterUserResponse(
            user=created_user.to_dict(),
            tokens={
                "access_token": access_token.access_token,
                "refresh_token": refresh_token.refresh_token,
                "token_type": "bearer"
            }
        )