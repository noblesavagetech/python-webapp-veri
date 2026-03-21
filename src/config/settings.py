"""Application configuration loaded from environment variables."""

import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    """Base configuration."""

    SECRET_KEY: str = os.getenv("SECRET_KEY", "dev-secret-key")
    DEBUG: bool = os.getenv("FLASK_DEBUG", "0") == "1"
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "5000"))
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    ALLOWED_ORIGINS: list[str] = [
        o.strip()
        for o in os.getenv("ALLOWED_ORIGINS", "http://localhost:5000").split(",")
        if o.strip()
    ]


class DevelopmentConfig(Config):
    """Development-specific configuration."""

    DEBUG = True


class ProductionConfig(Config):
    """Production-specific configuration."""

    DEBUG = False


class TestingConfig(Config):
    """Testing-specific configuration."""

    TESTING = True
    DEBUG = True


_configs = {
    "development": DevelopmentConfig,
    "production": ProductionConfig,
    "testing": TestingConfig,
}


def get_config() -> Config:
    """Return the active configuration class based on FLASK_ENV."""
    env = os.getenv("FLASK_ENV", "development")
    return _configs.get(env, DevelopmentConfig)()
