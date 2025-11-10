"""JWT authentication utilities."""
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
import jwt  # PyJWT
from functools import lru_cache

from app.settings import get_settings


@lru_cache(maxsize=1)
def _get_jwt_config() -> Dict[str, Any]:
    """Get JWT configuration - cached."""
    settings = get_settings()
    return {
        "secret_key": settings.jwt_secret_key,
        "algorithm": settings.jwt_algorithm,
        "expiration_minutes": settings.jwt_expiration_minutes,
    }


def create_access_token(data: Dict[str, Any]) -> str:
    """Create JWT access token."""
    config = _get_jwt_config()
    expire = datetime.utcnow() + timedelta(minutes=config["expiration_minutes"])
    to_encode = data.copy()
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(
        to_encode,
        config["secret_key"],
        algorithm=config["algorithm"]
    )
    return encoded_jwt


def verify_token(token: str) -> Optional[Dict[str, Any]]:
    """Verify and decode JWT token."""
    config = _get_jwt_config()
    try:
        payload = jwt.decode(
            token,
            config["secret_key"],
            algorithms=[config["algorithm"]]
        )
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

