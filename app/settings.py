"""Settings module - loads configuration from environment variables."""
from functools import lru_cache
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment."""
    
    db_type: str = "postgresql"
    db_host: str = "localhost"
    db_port: int = 5432
    db_user: str = "appuser"
    db_password: str = "s3cr3t"
    db_name: str = "app"
    
    jwt_secret_key: str = "your-secret-key-change-in-production"
    jwt_algorithm: str = "HS256"
    jwt_expiration_minutes: int = 30
    
    rate_limit_per_minute: int = 100
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Cached settings getter - functional approach."""
    return Settings()


def get_database_url(settings: Optional[Settings] = None) -> str:
    """Construct database URL from settings."""
    s = settings or get_settings()
    return f"{s.db_type}://{s.db_user}:{s.db_password}@{s.db_host}:{s.db_port}/{s.db_name}"

