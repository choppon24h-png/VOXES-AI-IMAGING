from fastapi import APIRouter
from app.core.config import settings

router = APIRouter()


@router.get("/system/info", tags=["System"])
def system_info():
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
        "status": "foundation_ready",
    }
