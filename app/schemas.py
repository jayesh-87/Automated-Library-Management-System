# File: app/schemas.py
# Description: Defines Pydantic models for data validation.
# Updated to Pydantic V2 standards using ConfigDict.

from pydantic import BaseModel, ConfigDict
from datetime import date
from typing import Optional

class BookBase(BaseModel):
    title: str
    author: str
    isbn: str
    total_copies: int

class BookCreate(BookBase):
    pass

class BookResponse(BookBase):
    id: int
    available_copies: int
    
    # Updated: Pydantic V2 style configuration
    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    name: str
    membership_id: str

class BorrowRequest(BaseModel):
    user_id: int
    book_id: int

class BorrowResponse(BaseModel):
    id: int
    user_id: int
    book_id: int
    borrow_date: date
    due_date: date
    return_date: Optional[date] = None
    fine_amount: float
    
    # Updated: Pydantic V2 style configuration
    model_config = ConfigDict(from_attributes=True)