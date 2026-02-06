from fastapi import FastAPI
from core.config import appConfig
from modules.health.controller import router as health_router

app = FastAPI(title=appConfig.app_name, version=appConfig.app_version)
app.include_router(health_router, prefix=appConfig.api_prefix)
