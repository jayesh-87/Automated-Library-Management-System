from sqlalchemy.orm import Session
from .. import models, schemas
from datetime import date, timedelta

class LibraryService:
    @staticmethod
    def calculate_fine(due_date: date, return_date: date) -> float:
        if return_date <= due_date:
            return 0.0
        days_overdue = (return_date - due_date).days
        return float(days_overdue * 5.0)  # 5 units per day

    @staticmethod
    def borrow_book(db: Session, user_id: int, book_id: int):
        book = db.query(models.Book).filter(models.Book.id == book_id).first()
        if not book or book.available_copies <= 0:
            return None
        
        # Check if user already borrowed this book and hasn't returned it
        existing = db.query(models.BorrowRecord).filter(
            models.BorrowRecord.user_id == user_id,
            models.BorrowRecord.book_id == book_id,
            models.BorrowRecord.return_date == None
        ).first()
        
        if existing:
            return "Already borrowed"

        due_date = date.today() + timedelta(days=14)
        new_record = models.BorrowRecord(
            user_id=user_id,
            book_id=book_id,
            due_date=due_date
        )
        
        book.available_copies -= 1
        db.add(new_record)
        db.commit()
        db.refresh(new_record)
        return new_record

    @staticmethod
    def return_book(db: Session, borrow_id: int):
        record = db.query(models.BorrowRecord).filter(models.BorrowRecord.id == borrow_id).first()
        if not record or record.return_date:
            return None
        
        record.return_date = date.today()
        record.fine_amount = LibraryService.calculate_fine(record.due_date, record.return_date)
        
        book = db.query(models.Book).filter(models.Book.id == record.book_id).first()
        book.available_copies += 1
        
        db.commit()
        db.refresh(record)
        return record