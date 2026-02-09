from fastapi import FastAPI
from contextlib import asynccontextmanager
import structlog
from app.core.config import settings

logger = structlog.get_logger()

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("startup", env=settings.ENVIRONMENT)
    yield
    logger.info("shutdown")

app = FastAPI(
    title=settings.PROJECT_NAME,
    lifespan=lifespan,
    docs_url="/api/docs" if settings.ENVIRONMENT != "prod" else None
)

@app.get("/health")
async def health_check():
    return {"status": "ok", "env": settings.ENVIRONMENT}