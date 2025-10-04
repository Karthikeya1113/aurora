import uuid
from sqlalchemy import Column, String, Text, ForeignKey, Enum
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import enum

Base = declarative_base()

class UserRole(str, enum.Enum):
        planner = "planner"
        analyst = "analyst"
        admin = "admin"

class User(Base):
        __tablename__ = "users"

        id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
        email = Column(String, unique=True, index=True, nullable=False)
        name = Column(String, nullable=False)
        hashed_password = Column(String, nullable=False)
        role = Column(Enum(UserRole), nullable=False, default=UserRole.planner)

        projects = relationship("Project", back_populates="owner")


class Project(Base):
        __tablename__ = "projects"

        id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
        name = Column(String, index=True, nullable=False)
        description = Column(Text, nullable=True)
        config = Column(JSONB, nullable=True)

        owner_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
        owner = relationship("User", back_populates="projects")


