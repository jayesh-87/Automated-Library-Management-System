# File: app/routes/books.py
# Description: API endpoints for book inventory management.
# Updated to Pydantic V2 model_dump() to resolve deprecation warnings.

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter()

@router.post("/")
def add_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    """Adds a new book to the library inventory."""
    existing = db.query(models.Book).filter_by(isbn=book.isbn).first()
    if existing:
        raise HTTPException(status_code=400, detail="Book already exists")

    # Updated .dict() to .model_dump() for Pydantic V2 compatibility
    new_book = models.Book(**book.model_dump())
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return {"message": "Book added successfully", "id": new_book.id}

@router.get("/")
def list_books(db: Session = Depends(get_db)):
    """Lists all books in the inventory."""
    return db.query(models.Book).all()

@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    """Deletes a book from the inventory by ID."""
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(book)
    db.commit()
    return {"message": "Book deleted successfully"}