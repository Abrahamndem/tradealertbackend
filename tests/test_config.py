"""Configuration tests."""

import os
from pydantic import ValidationError

from config import Settings


def test_settings_defaults(monkeypatch):
    """Test that settings load with correct defaults."""
    # Clear relevant environment variables
    for key in ["DATABASE_URL", "JWT_SECRET", "ALLOWED_ORIGINS"]:
        monkeypatch.delenv(key, raising=False)

    # JWT_SECRET is required, so we must set it
    monkeypatch.setenv("JWT_SECRET", "test-secret-key-for-testing")

    # Create settings instance
    settings = Settings()

    # Assert defaults
    assert settings.database_url == "sqlite:///./alarttrade.db"
    assert settings.binance_base_url == "https://api.binance.com"
    assert settings.binance_ws_url == "wss://stream.binance.com:9443/ws"
    assert settings.scan_interval_minutes == 5
    assert settings.scan_timeframe == "4h"
    assert settings.firebase_credentials_path is None
    assert settings.jwt_secret == "test-secret-key-for-testing"
    assert settings.jwt_algorithm == "HS256"
    assert settings.jwt_expire_hours == 168
    assert settings.host == "0.0.0.0"
    assert settings.port == 8000
    assert settings.debug is False  # Should default to False for security
    assert settings.log_level == "INFO"
    assert settings.allowed_origins == []  # Should be empty list by default


def test_settings_from_env(monkeypatch):
    """Test that settings correctly read from environment variables."""
    # Set environment variables
    monkeypatch.setenv("DATABASE_URL", "postgresql://test:test@localhost:5432/testdb")
    monkeypatch.setenv("BINANCE_BASE_URL", "https://testnet.binance.vision")
    monkeypatch.setenv("BINANCE_WS_URL", "wss://testnet.binance.vision/ws")
    monkeypatch.setenv("SCAN_INTERVAL_MINUTES", "10")
    monkeypatch.setenv("SCAN_TIMEFRAME", "1h")
    monkeypatch.setenv("FIREBASE_CREDENTIALS_PATH", "/path/to/firebase.json")
    monkeypatch.setenv("JWT_SECRET", "another-test-secret")
    monkeypatch.setenv("JWT_ALGORITHM", "HS512")
    monkeypatch.setenv("JWT_EXPIRE_HOURS", "24")
    monkeypatch.setenv("HOST", "127.0.0.1")
    monkeypatch.setenv("PORT", "3000")
    monkeypatch.setenv("DEBUG", "true")
    monkeypatch.setenv("LOG_LEVEL", "DEBUG")
    # For allowed_origins, we need to test how it's parsed from env
    # Since we're using List[str], we'll test with comma-separated values
    monkeypatch.setenv("ALLOWED_ORIGINS", "https://example.com,https://app.example.com")

    # Create settings instance
    settings = Settings()

    # Assert values from environment
    assert str(settings.database_url) == "postgresql://test:test@localhost:5432/testdb"
    assert settings.binance_base_url == "https://testnet.binance.vision"
    assert settings.binance_ws_url == "wss://testnet.binance.vision/ws"
    assert settings.scan_interval_minutes == 10
    assert settings.scan_timeframe == "1h"
    assert settings.firebase_credentials_path == "/path/to/firebase.json"
    assert settings.jwt_secret == "another-test-secret"
    assert settings.jwt_algorithm == "HS512"
    assert settings.jwt_expire_hours == 24
    assert settings.host == "127.0.0.1"
    assert settings.port == 3000
    assert settings.debug is True
    assert settings.log_level == "DEBUG"
    assert settings.allowed_origins == ["https://example.com", "https://app.example.com"]


def test_jwt_secret_required(monkeypatch):
    """Test that JWT_SECRET is required and raises validation error if missing."""
    # Remove JWT_SECRET from environment
    monkeypatch.delenv("JWT_SECRET", raising=False)

    # Should raise ValidationError because JWT_SECRET is required
    with pytest.raises(Exception):  # Could be ValidationError or similar
        Settings()