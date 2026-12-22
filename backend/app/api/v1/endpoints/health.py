"""System health check endpoint (liveness probe)."""

from fastapi import APIRouter

from backend.app.core.config import settings

router = APIRouter(tags=["System"])


@router.get("/health")
async def health_check() -> dict[str, str]:
    """Kiểm tra server FastAPI đang hoạt động."""
    return {
        "status": "ok",
        "app": settings.PROJECT_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.ENVIRONMENT,
    }
