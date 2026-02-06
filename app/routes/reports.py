# File: app/routes/reports.py
# Description: This file defines administrative reporting endpoints for the library.
# It includes logic for finding overdue books and generating system-wide statistics.

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models
from datetime import date

router = APIRouter()

@router.get("/overdue")
def get_overdue_books(db: Session = Depends(get_db)):
    """
    Fetch all books currently overdue.
    Checks borrow records where the return date is null and the due date has passed.
    """
    today = date.today()
    overdue = db.query(models.BorrowRecord).filter(
        models.BorrowRecord.return_date == None,
        models.BorrowRecord.due_date < today
    ).all()
    return overdue

@router.get("/stats")
def get_library_stats(db: Session = Depends(get_db)):
    """
    Get high-level statistics for the library.
    Returns counts for total books, users, active borrows, and records with fines.
    """
    return {
        "total_books": db.query(models.Book).count(),
        "total_users": db.query(models.User).count(),
        "active_borrows": db.query(models.BorrowRecord).filter(models.BorrowRecord.return_date == None).count(),
        "total_fines_collected": db.query(models.BorrowRecord).filter(models.BorrowRecord.fine_amount > 0).count()
    }