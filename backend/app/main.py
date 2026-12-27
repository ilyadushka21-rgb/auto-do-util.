from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.core.config import settings
from app.database.session import engine

app = FastAPI(
    title="Automotive AI Platform API",
    version="0.1.0",
    description="API автомобильной платформы: каталог, импорт, расчёты и CRM.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    """Liveness probe: confirms that the API process is responding."""
    return {"status": "ok", "service": "automotive-api"}


@app.get("/health/ready", tags=["system"])
def readiness_check() -> dict[str, str]:
    """Readiness probe: confirms that the API can reach PostgreSQL."""
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database connection is unavailable",
        ) from exc

    return {"status": "ok", "database": "connected"}


@app.get("/api/v1", tags=["system"])
def api_root() -> dict[str, str]:
    return {"message": "Automotive AI Platform API", "version": "v1"}
