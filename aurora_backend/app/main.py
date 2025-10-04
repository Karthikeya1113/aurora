from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# This import will now work because the file exists
from .api.api import api_router

app = FastAPI(
    title="AURORA Project API",
    description="API for the Adaptive Urban Reduction & Optimization Research platform.",
    version="0.1.0",
)

# CORS (Cross-Origin Resource Sharing) middleware
# This allows your frontend (running on a different address)
# to communicate with your backend.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, you should restrict this to your frontend's domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", tags=["Root"])
async def read_root():
    """
    A simple root endpoint to confirm the API is running.
    """
    return {"message": "Welcome to the AURORA API!"}

# Include the main API router from api/api.py
app.include_router(api_router, prefix="/api/v1")

