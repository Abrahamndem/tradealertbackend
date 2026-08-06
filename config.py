"""Application configuration loaded from environment variables."""

from pydantic_settings import BaseSettings
from typing import Optional, List
import os


class Settings(BaseSettings):
    # Database
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./alarttrade.db")

    # Binance API
    binance_base_url: str = "https://api.binance.com"
    binance_ws_url: str = "wss://stream.binance.com:9443/ws"

    # Scanner
    scan_interval_minutes: int = 5
    scan_timeframe: str = "4h"

    # Firebase
    firebase_credentials_path: Optional[str] = None

    # Auth
    jwt_secret: str
    jwt_algorithm: str = "HS256"
    jwt_expire_hours: int = 168  # 7 days

    # Server
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False  # Default to False for security
    log_level: str = "INFO"

    # CORS
    allowed_origins: List[str] = []  # Must be set via environment variable

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False
        extra = "ignore"


settings = Settings()
