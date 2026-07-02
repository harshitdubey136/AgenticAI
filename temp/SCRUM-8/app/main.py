from fastapi import FastAPI
from sqlalchemy.orm import Session
from app.database import engine, Base, get_db
from app.routes import auth
from app.models import user as user_model # Import models to ensure they are registered with Base

app = FastAPI(
    title="FastAPI Login Page Backend",
    description="Backend for a simple login page with user registration and authentication.",
    version="1.0.0",
)

@app.on_event("startup")
def on_startup():
    # Create database tables if they don't exist
    Base.metadata.create_all(bind=engine)

app.include_router(auth.router)

@app.get("/")
async def root():
    return {"message": "Welcome to the FastAPI Login Backend!"}