import uuid
from pydantic import BaseModel, EmailStr
from typing import Optional

    # Import the UserRole enum from models to reuse it
from app.database.models import UserRole

    # Shared properties
class UserBase(BaseModel):
        email: EmailStr
        name: str
        role: Optional[UserRole] = UserRole.planner

    # Properties to receive via API on creation
class UserCreate(UserBase):
        password: str

    # Properties to receive via API on update
class UserUpdate(UserBase):
        password: Optional[str] = None

    # Properties stored in DB
class UserInDB(UserBase):
        id: uuid.UUID
        hashed_password: str

        class Config:
            orm_mode = True

    # Properties to return to client
class User(UserBase):
        id: uuid.UUID

        class Config:
            orm_mode = True

