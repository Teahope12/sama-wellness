from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# ---------------------------
# SCHEMA USED FOR REGISTRATION
# ---------------------------
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str


# ---------------------------
# USER MODEL (OPTIONAL)
# Used for DB → Pydantic conversion if needed
# ---------------------------
class User(BaseModel):
    id: Optional[str]
    name: str
    email: EmailStr
    password: Optional[str] = None

    gender: Optional[str] = None
    is_verified: bool = False

    verification_token: Optional[str] = None
    verification_expires_at: Optional[datetime] = None

    magic_link_token: Optional[str] = None
    magic_link_expires_at: Optional[datetime] = None

    last_login_at: Optional[datetime] = None

    roles: str = "user"
    wellness_score: int = 0
    dosha_type: Optional[str] = None
    onboarding_completed: bool = False

    profile_picture_url: Optional[str] = None
    deleted_at: Optional[datetime] = None

    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()
