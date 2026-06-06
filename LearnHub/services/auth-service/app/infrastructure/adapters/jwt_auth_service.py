from datetime import datetime, timedelta
from typing import Optional
from uuid import UUID, uuid4
from jose import jwt, JWTError
from app.config import get_settings
from app.domain.entities.token import Token
from app.domain.ports.auth_service import IAuthService

settings = get_settings()


class JwtAuthService(IAuthService):
    def __init__(self):
        self.secret_key = settings.jwt_secret
        self.algorithm = settings.jwt_algorithm
        self.access_token_expire = settings.access_token_expire_minutes
        self.refresh_token_expire = settings.refresh_token_expire_days

    def create_access_token(self, user_id: UUID, expires_minutes: Optional[int] = None) -> Token:
        expire = datetime.utcnow() + timedelta(minutes=expires_minutes or self.access_token_expire)
        payload = {
            "sub": str(user_id),
            "type": "access",
            "exp": expire,
            "iat": datetime.utcnow(),
            "jti": str(uuid4())
        }
        token = jwt.encode(payload, self.secret_key, algorithm=self.algorithm)
        return Token(
            user_id=user_id,
            token_type="access",
            access_token=token,
            expires_at=expire
        )

    def create_refresh_token(self, user_id: UUID, expires_days: Optional[int] = None) -> Token:
        expire = datetime.utcnow() + timedelta(days=expires_days or self.refresh_token_expire)
        payload = {
            "sub": str(user_id),
            "type": "refresh",
            "exp": expire,
            "iat": datetime.utcnow(),
            "jti": str(uuid4())
        }
        token = jwt.encode(payload, self.secret_key, algorithm=self.algorithm)
        return Token(
            user_id=user_id,
            token_type="refresh",
            refresh_token=token,
            expires_at=expire
        )

    def verify_token(self, token: str) -> Optional[dict]:
        try:
            payload = jwt.decode(token, self.secret_key, algorithms=[self.algorithm])
            return payload
        except JWTError:
            return None

    def decode_token(self, token: str) -> Optional[dict]:
        return self.verify_token(token)