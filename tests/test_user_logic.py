"""Unit tests for user business logic."""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.dal.models import Base, User
from app.bl.user_logic import (
    create_user_fn,
    get_user_by_id_fn,
    authenticate_user_fn,
)
from app.security.password import hash_password, verify_password


@pytest.fixture
def test_db():
    """Create in-memory SQLite database for testing."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    SessionLocal = sessionmaker(bind=engine)
    yield SessionLocal
    Base.metadata.drop_all(engine)


def test_hash_and_verify_password():
    """Test password hashing and verification."""
    password = "test_password_123"
    hashed = hash_password(password)
    
    assert hashed != password
    assert verify_password(password, hashed) is True
    assert verify_password("wrong_password", hashed) is False


def test_create_user(test_db):
    """Test user creation."""
    # Mock transactional_context for testing
    from app.bl.user_logic import transactional_context
    from contextlib import contextmanager
    
    @contextmanager
    def mock_transactional():
        session = test_db()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()
    
    # Patch the transactional_context
    import app.bl.user_logic as user_logic_module
    original_context = user_logic_module.transactional_context
    user_logic_module.transactional_context = mock_transactional
    
    try:
        create_fn = create_user_fn()
        user_dict = create_fn("test@example.com", "password123")
        
        assert user_dict["email"] == "test@example.com"
        assert "id" in user_dict
        assert "password_hash" not in user_dict  # Security check
    finally:
        user_logic_module.transactional_context = original_context


def test_authenticate_user(test_db):
    """Test user authentication."""
    from app.bl.user_logic import transactional_context
    from contextlib import contextmanager
    
    @contextmanager
    def mock_transactional():
        session = test_db()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()
    
    import app.bl.user_logic as user_logic_module
    original_context = user_logic_module.transactional_context
    user_logic_module.transactional_context = mock_transactional
    
    try:
        # Create user first
        create_fn = create_user_fn()
        user_dict = create_fn("auth@example.com", "correct_password")
        
        # Test authentication
        auth_fn = authenticate_user_fn()
        authenticated = auth_fn("auth@example.com", "correct_password")
        assert authenticated is not None
        assert authenticated["email"] == "auth@example.com"
        
        # Test wrong password
        failed_auth = auth_fn("auth@example.com", "wrong_password")
        assert failed_auth is None
    finally:
        user_logic_module.transactional_context = original_context

