"""FastAPI routes - functional style, no classes."""
from typing import Dict, Any
from fastapi import APIRouter, Depends, HTTPException, status, Request
from pydantic import BaseModel, EmailStr

from app.bl.user_logic import (
    create_user_fn,
    get_user_by_id_fn,
    authenticate_user_fn,
)
from app.security.jwt import create_access_token
from app.security.rate_limit import rate_limit_middleware
from app.api.dependencies import get_current_user_id

router = APIRouter()


# Pydantic models for request/response
class UserCreate(BaseModel):
    """User creation request model."""
    email: EmailStr
    password: str


class UserLogin(BaseModel):
    """User login request model."""
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """Token response model."""
    access_token: str
    token_type: str = "bearer"


class UserResponse(BaseModel):
    """User response model."""
    id: str
    email: str


# Rate limit decorator
rate_limit = rate_limit_middleware(100)


@router.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
@rate_limit
async def create_user(
    user_data: UserCreate,
    request: Request
) -> UserResponse:
    """Create new user."""
    create_fn = create_user_fn()
    try:
        user_dict = create_fn(user_data.email, user_data.password)
        return UserResponse(**user_dict)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.post("/auth/login", response_model=TokenResponse)
@rate_limit
async def login(
    login_data: UserLogin,
    request: Request
) -> TokenResponse:
    """Authenticate user and return JWT token."""
    auth_fn = authenticate_user_fn()
    user_dict = auth_fn(login_data.email, login_data.password)
    
    if not user_dict:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    token = create_access_token(data={"sub": user_dict["id"]})
    return TokenResponse(access_token=token)


@router.get("/users/me", response_model=UserResponse)
@rate_limit
async def get_current_user(
    user_id: str = Depends(get_current_user_id),
    request: Request = None
) -> UserResponse:
    """Get current authenticated user."""
    get_fn = get_user_by_id_fn()
    user_dict = get_fn(user_id)
    
    if not user_dict:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    return UserResponse(**user_dict)

