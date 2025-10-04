from fastapi import APIRouter

# We can now import the auth router from the endpoints folder
from .endpoints import auth

api_router = APIRouter()

# Include the auth router.
# All routes from auth.py will now be available under the "/auth" prefix.
# For example, the registration endpoint will be at "/api/v1/auth/register".
api_router.include_router(auth.router, prefix="/auth", tags=["Authentication"])

