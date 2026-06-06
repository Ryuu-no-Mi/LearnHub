from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.database import get_db
from app.infrastructure.adapters.postgres_user_repository import PostgresUserRepository
from app.infrastructure.adapters.jwt_auth_service import JwtAuthService
from app.application.use_cases.register_user import RegisterUserUseCase, RegisterUserRequest
from app.application.use_cases.login_user import LoginUserUseCase, LoginRequest
from app.application.use_cases.refresh_token import RefreshTokenUseCase, RefreshTokenRequest
from app.application.use_cases.get_current_user import GetCurrentUserUseCase
from pydantic import BaseModel, EmailStr

router = APIRouter()
security = HTTPBearer()


class RegisterRequest(BaseModel):
    email: EmailStr
    username: str
    password: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class RefreshRequest(BaseModel):
    refresh_token: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str


class UserResponse(BaseModel):
    id: str
    email: str
    username: str
    is_active: bool
    is_verified: bool


@router.post("/register", response_model=dict)
async def register(request: RegisterRequest, db: AsyncSession = Depends(get_db)):
    try:
        user_repo = PostgresUserRepository(db)
        auth_service = JwtAuthService()
        use_case = RegisterUserUseCase(user_repo, auth_service)

        result = use_case.execute(RegisterUserRequest(
            email=request.email,
            username=request.username,
            password=request.password
        ))

        return {"user": result.user, "tokens": result.tokens}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.post("/login", response_model=dict)
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    try:
        user_repo = PostgresUserRepository(db)
        auth_service = JwtAuthService()
        use_case = LoginUserUseCase(user_repo, auth_service)

        result = use_case.execute(LoginRequest(
            email=request.email,
            password=request.password
        ))

        return {"user": result.user, "tokens": result.tokens}
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))


@router.post("/refresh", response_model=dict)
async def refresh(request: RefreshRequest):
    try:
        auth_service = JwtAuthService()
        use_case = RefreshTokenUseCase(auth_service)

        result = use_case.execute(RefreshTokenRequest(
            refresh_token=request.refresh_token
        ))

        return {
            "access_token": result.access_token,
            "refresh_token": result.refresh_token,
            "token_type": result.token_type
        }
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))


@router.get("/me", response_model=dict)
async def get_me(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: AsyncSession = Depends(get_db)
):
    try:
        token = credentials.credentials
        auth_service = JwtAuthService()
        payload = auth_service.verify_token(token)

        if not payload or payload.get("type") != "access":
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

        user_id = payload.get("sub")
        user_repo = PostgresUserRepository(db)
        use_case = GetCurrentUserUseCase(user_repo)

        user = await use_case.execute(user_id)
        return user.to_dict()
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))