"""Password hashing utilities - using bcrypt for security."""
import bcrypt
from functools import lru_cache


@lru_cache(maxsize=1)
def _get_bcrypt_rounds() -> int:
    """Get bcrypt rounds - cached."""
    return 12  # Balance between security and performance


def hash_password(password: str) -> str:
    """Hash password with bcrypt - salted automatically."""
    # bcrypt automatically salts passwords
    salt = bcrypt.gensalt(rounds=_get_bcrypt_rounds())
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')


def verify_password(password: str, password_hash: str) -> bool:
    """Verify password against hash."""
    return bcrypt.checkpw(
        password.encode('utf-8'),
        password_hash.encode('utf-8')
    )

