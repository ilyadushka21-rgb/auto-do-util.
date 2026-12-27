from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings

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
    return {"status": "ok", "service": "automotive-api"}


@app.get("/api/v1", tags=["system"])
def api_root() -> dict[str, str]:
    return {"message": "Automotive AI Platform API", "version": "v1"}
