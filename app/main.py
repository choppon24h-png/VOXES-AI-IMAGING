from fastapi import FastAPI
from app.core.config import settings
from app.api.v1.system import router as system_router

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "API fundacional do VOXES AI IMAGING. "
        "Saídas futuras de IA serão sugestões para revisão humana."
    ),
)

app.include_router(system_router, prefix="/api/v1")


@app.get("/health", tags=["Health"])
def health():
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_env,
    }


@app.get("/", tags=["Root"])
def root():
    return {
        "service": settings.app_name,
        "docs": "/docs",
        "health": "/health",
    }
