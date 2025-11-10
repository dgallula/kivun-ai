"""User business logic as higher-order functions."""
from typing import Callable, Optional, Dict, Any
from functools import partial
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.dal.models import User
from app.dal.session import transactional_context
from app.security.password import hash_password, verify_password


def _create_user_pure(session: Session, email: str, password: str) -> Dict[str, Any]:
    """Pure function for user creation - no side effects except DB."""
    password_hash = hash_password(password)
    user = User(email=email, password_hash=password_hash)
    session.add(user)
    session.flush()  # Get ID without committing
    return user.to_dict()


def _get_user_by_id_pure(session: Session, user_id: str) -> Optional[Dict[str, Any]]:
    """Pure function to get user by ID."""
    stmt = select(User).where(User.id == user_id)
    user = session.scalar(stmt)
    return user.to_dict() if user else None


def _get_user_by_email_pure(session: Session, email: str) -> Optional[User]:
    """Pure function to get user by email - returns model for auth."""
    stmt = select(User).where(User.email == email)
    return session.scalar(stmt)


def _authenticate_pure(session: Session, email: str, password: str) -> Optional[Dict[str, Any]]:
    """Pure authentication function."""
    user = _get_user_by_email_pure(session, email)
    if not user:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user.to_dict()


# Higher-order functions that return transactional functions
def create_user_fn() -> Callable[[str, str], Dict[str, Any]]:
    """Higher-order function returning transactional user creation."""
    def _create_with_transaction(email: str, password: str) -> Dict[str, Any]:
        with transactional_context() as session:
            try:
                return _create_user_pure(session, email, password)
            except IntegrityError:
                session.rollback()
                raise ValueError("Email already exists")
    return _create_with_transaction


def get_user_by_id_fn() -> Callable[[str], Optional[Dict[str, Any]]]:
    """Higher-order function returning user retrieval by ID."""
    def _get_with_session(user_id: str) -> Optional[Dict[str, Any]]:
        with transactional_context() as session:
            return _get_user_by_id_pure(session, user_id)
    return _get_with_session


def get_user_by_email_fn() -> Callable[[str], Optional[Dict[str, Any]]]:
    """Higher-order function returning user retrieval by email."""
    def _get_with_session(email: str) -> Optional[Dict[str, Any]]:
        with transactional_context() as session:
            user = _get_user_by_email_pure(session, email)
            return user.to_dict() if user else None
    return _get_with_session


def authenticate_user_fn() -> Callable[[str, str], Optional[Dict[str, Any]]]:
    """Higher-order function returning authentication function."""
    def _auth_with_session(email: str, password: str) -> Optional[Dict[str, Any]]:
        with transactional_context() as session:
            return _authenticate_pure(session, email, password)
    return _auth_with_session

