"""Rate limiting middleware - functional approach."""
from functools import wraps
from typing import Callable, Dict
from time import time
from collections import defaultdict
from fastapi import Request, HTTPException, status

from app.settings import get_settings

# In-memory store (use Redis in production)
_rate_limit_store: Dict[str, list] = defaultdict(list)


def _clean_old_entries(store: Dict[str, list], window_seconds: int = 60) -> None:
    """Clean old entries from rate limit store."""
    current_time = time()
    for key in list(store.keys()):
        store[key] = [
            timestamp
            for timestamp in store[key]
            if current_time - timestamp < window_seconds
        ]
        if not store[key]:
            del store[key]


def rate_limit_middleware(limit_per_minute: int = 100) -> Callable:
    """Higher-order function returning rate limit decorator."""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(request: Request, *args, **kwargs):
            client_ip = request.client.host if request.client else "unknown"
            current_time = time()
            
            # Clean old entries
            _clean_old_entries(_rate_limit_store)
            
            # Check rate limit
            if len(_rate_limit_store[client_ip]) >= limit_per_minute:
                raise HTTPException(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    detail="Rate limit exceeded"
                )
            
            # Add current request
            _rate_limit_store[client_ip].append(current_time)
            
            return await func(request, *args, **kwargs)
        return wrapper
    return decorator

