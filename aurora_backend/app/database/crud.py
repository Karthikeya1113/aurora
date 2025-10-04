from sqlalchemy.orm import Session
from . import models
from app import schemas
# We can now import and use the security functions
from app.core import security

def get_user_by_email(db: Session, email: str):
        return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    # We now call our secure function instead of the placeholder
    hashed_password = security.get_password_hash(user.password)
    db_user = models.User(
        email=user.email,
        name=user.name,
            hashed_password=hashed_password,
            role=user.role
        )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
    

