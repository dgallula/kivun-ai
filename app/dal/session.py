"""Database session factory and transactional helpers."""
from contextlib import contextmanager
from functools import wraps
from typing import Callable, TypeVar, Generator, Any
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import NullPool

from app.settings import get_settings, get_database_url

T = TypeVar("T")

# Global engine and session factory
_engine = None
_SessionLocal = None


def init_db() -> None:
    """Initialize database engine and session factory."""
    global _engine, _SessionLocal
    if _engine is None:
        settings = get_settings()
        database_url = get_database_url(settings)
        # Use NullPool for better transaction control
        _engine = create_engine(
            database_url,
            poolclass=NullPool,
            echo=False,  # Never log queries with secrets
        )
        _SessionLocal = sessionmaker(
            autocommit=False,
            autoflush=False,
            bind=_engine,
        )


def get_db_session() -> Generator[Session, None, None]:
    """Get database session - functional generator."""
    init_db()
    if _SessionLocal is None:
        raise RuntimeError("Database not initialized")
    
    session = _SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


@contextmanager
def transactional_context() -> Generator[Session, None, None]:
    """Transactional context manager - functional approach."""
    init_db()
    if _SessionLocal is None:
        raise RuntimeError("Database not initialized")
    
    session = _SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def transactional(func: Callable[..., T]) -> Callable[..., T]:
    """Decorator for transactional operations - higher-order function."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> T:
        with transactional_context() as session:
            # Inject session as first argument if function expects it
            if 'session' in func.__code__.co_varnames:
                return func(session, *args, **kwargs)
            return func(*args, **kwargs)
    return wrapper

