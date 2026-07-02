from fastapi import FastAPI

from app.config.settings import settings
from app.routers.jira_router import router as jira_router
from app.routers.code_router import router as code_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)

app.include_router(code_router)


@app.get("/")
def home():
    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "Running"
    }