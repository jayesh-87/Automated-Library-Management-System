from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.library_service import LibraryService
from .. import schemas

router = APIRouter(prefix="/borrow", tags=["Borrowing Operations"])

@router.post("/", response_model=schemas.BorrowResponse)
def borrow_book(request: schemas.BorrowRequest, db: Session = Depends(get_db)):
    result = LibraryService.borrow_book(db, request.user_id, request.book_id)
    if result == "Already borrowed":
        raise HTTPException(status_code=400, detail="Book already borrowed by this user.")
    if not result:
        raise HTTPException(status_code=400, detail="Book not available or not found.")
    return result

@router.post("/return/{borrow_id}", response_model=schemas.BorrowResponse)
def return_book(borrow_id: int, db: Session = Depends(get_db)):
    result = LibraryService.return_book(db, borrow_id)
    if not result:
        raise HTTPException(status_code=404, detail="Borrow record not found or already returned.")
    return result