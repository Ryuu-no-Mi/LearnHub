# API routes
from fastapi import APIRouter

from app.infrastructure.api.auth_routes import router as auth_router

router = APIRouter(prefix="/api/auth")
router.include_router(auth_router)