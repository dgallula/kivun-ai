"""SQLAlchemy models - DAL layer."""
from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declarative_base
import uuid

Base = declarative_base()


def generate_uuid() -> str:
    """Pure function to generate UUID."""
    return str(uuid.uuid4())


class User(Base):
    """User model - DAL representation."""
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=False), primary_key=True, default=generate_uuid)
    email = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    
    def to_dict(self) -> dict:
        """Convert model to dict - functional approach."""
        return {
            "id": self.id,
            "email": self.email,
            # Never return password_hash in to_dict
        }

