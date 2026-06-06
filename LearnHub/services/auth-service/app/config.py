from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://learnhub:learnhub123@localhost:5432/auth_db"
    redis_url: str = "redis://localhost:6379"

    jwt_secret: str = "supersecretkey123"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7

    service_name: str = "auth-service"
    service_host: str = "0.0.0.0"
    service_port: int = 8001

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    return Settings()