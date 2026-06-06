from dataclasses import dataclass
from app.domain.entities.token import Token
from app.domain.ports.auth_service import IAuthService


@dataclass
class RefreshTokenRequest:
    refresh_token: str


@dataclass
class RefreshTokenResponse:
    access_token: str
    refresh_token: str
    token_type: str


class RefreshTokenUseCase:
    def __init__(self, auth_service: IAuthService):
        self.auth_service = auth_service

    def execute(self, request: RefreshTokenRequest) -> RefreshTokenResponse:
        payload = self.auth_service.verify_token(request.refresh_token)
        if not payload:
            raise ValueError("Invalid or expired refresh token")

        if payload.get("type") != "refresh":
            raise ValueError("Invalid token type")

        user_id = payload.get("sub")
        new_access_token = self.auth_service.create_access_token(user_id)
        new_refresh_token = self.auth_service.create_refresh_token(user_id)

        return RefreshTokenResponse(
            access_token=new_access_token.access_token,
            refresh_token=new_refresh_token.refresh_token,
            token_type="bearer"
        )