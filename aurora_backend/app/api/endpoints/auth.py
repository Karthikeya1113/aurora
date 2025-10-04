from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

# All these files now exist, so we can import them without errors.
from app import schemas
from app.database import crud
from app.database.session import get_db

router = APIRouter()


@router.post("/register", response_model=schemas.User, status_code=status.HTTP_201_CREATED)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """
    Endpoint to register a new user.
    - It receives the user's details (name, email, password).
    - Checks if a user with that email already exists.
    - If not, it creates the new user in the database.
    - Returns the created user's data (without the password).
    """
    db_user = crud.get_user_by_email(db, email=user.email)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )
    return crud.create_user(db=db, user=user)


@router.post("/login")
def login_for_access_token():
    """
    Endpoint for user login.
    We will add the full code for this later.
    """
    # Placeholder response
    return {"message": "User login endpoint is ready"}

