# core/config.py
from pydantic_settings import BaseSettings, SettingsConfigDict

class AppConfig(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8-sig",  # 关键：吞掉 BOM
    )

    app_name: str = "py-fastapi-template-simple"
    app_version: str = "0.1.0"
    host: str = "127.0.0.1"
    port: int = 5000
    api_prefix: str = "/api/v1"
    log_level: str = "info"

appConfig = AppConfig()
