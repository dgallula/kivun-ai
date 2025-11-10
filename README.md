# Secure FastAPI REST API - Functional Style

Minimal but solid REST API in Python (FastAPI) with functional programming style, DAL layer, BL as higher-order functions, and security controls.

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── settings.py
│   ├── dal/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   └── session.py
│   ├── bl/
│   │   ├── __init__.py
│   │   └── user_logic.py
│   ├── security/
│   │   ├── __init__.py
│   │   ├── password.py
│   │   ├── jwt.py
│   │   └── rate_limit.py
│   └── api/
│       ├── __init__.py
│       ├── dependencies.py
│       └── routes.py
├── tests/
│   ├── __init__.py
│   └── test_user_logic.py
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
├── alembic.ini
├── .env.example
├── requirements.txt
└── README.md
```

## Setup Instructions

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your database credentials
   ```

3. **Run database migrations:**
   ```bash
   alembic revision --autogenerate -m "Initial migration"
   alembic upgrade head
   ```

4. **Run the application:**
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Run tests:**
   ```bash
   pytest tests/
   ```

## API Endpoints

- `POST /api/v1/users` - Create user
- `POST /api/v1/auth/login` - Login and get JWT token
- `GET /api/v1/users/me` - Get current user (requires JWT)

## Security Features

- ✅ Parametrized queries (via SQLAlchemy ORM)
- ✅ Salted password hashing (bcrypt)
- ✅ JWT authentication
- ✅ Rate limiting (100 requests/minute)
- ✅ Transactions for all CRUD operations
- ✅ No secrets in logs
- ✅ No plain-text passwords in responses

