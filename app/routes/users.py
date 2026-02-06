# File: app/routes/users.py
# Description: API endpoints for user registration and management.
# Updated to Pydantic V2 model_dump() to resolve deprecation warnings.

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter()

@router.post("/")
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """Registers a new library user with a unique membership ID."""
    if db.query(models.User).filter_by(membership_id=user.membership_id).first():
        raise HTTPException(status_code=400, detail="Membership ID already exists")

    # Updated .dict() to .model_dump() for Pydantic V2 compatibility
    new_user = models.User(**user.model_dump())
    db.add(new_user)
    db.commit()
    return {"message": "User registered successfully"}

@router.get("/")
def list_users(db: Session = Depends(get_db)):
    """Retrieves a list of all registered users."""
    return db.query(models.User).all()