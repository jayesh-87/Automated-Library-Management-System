# File: tests/test_api.py
# Description: API and Integration tests for the Library Management System.
# This version includes verbose logging for easier debugging and visibility.

import os
import sys
import pytest
import json
from httpx import ASGITransport, AsyncClient

# Path fix for 'app' module discovery
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.main import app

# Base URL for tests
BASE_URL = "http://test"

def log_step(step_name):
    print(f"\n{'='*20} STEP: {step_name} {'='*20}")

def log_data(label, data):
    print(f"[{label}]: {json.dumps(data, indent=2)}")

@pytest.mark.asyncio
async def test_end_to_end_library_workflow():
    """
    Integration Test: Section 8 of Test Plan.
    Covers: Add Book -> Register User -> Borrow -> Return -> Verify Stats.
    """
    async with AsyncClient(transport=ASGITransport(app=app), base_url=BASE_URL) as ac:
        
        # 1. Add a new book
        log_step("ADD NEW BOOK")
        book_data = {
            "title": "Automated Testing Pro",
            "author": "SDET Master",
            "isbn": "978-1234567890",
            "total_copies": 5
        }
        log_data("Request Payload", book_data)
        response = await ac.post("/books/", json=book_data)
        log_data("Response Body", response.json())
        print(f"Outcome: Status Code {response.status_code}")
        assert response.status_code == 200
        
        # 2. Register a user
        log_step("REGISTER USER")
        user_data = {
            "name": "Jayesh Solanke",
            "membership_id": "LIB-001"
        }
        log_data("Request Payload", user_data)
        response = await ac.post("/users/", json=user_data)
        log_data("Response Body", response.json())
        print(f"Outcome: Status Code {response.status_code}")
        assert response.status_code == 200
        
        # 3. List books to get the ID
        log_step("FETCH BOOK ID")
        response = await ac.get("/books/")
        books = response.json()
        book_id = books[0]["id"]
        print(f"Found Book ID: {book_id}")
        
        # 4. Borrow the book
        log_step("BORROW BOOK")
        borrow_data = {
            "user_id": 1, 
            "book_id": book_id
        }
        log_data("Request Payload", borrow_data)
        response = await ac.post("/library/borrow/", json=borrow_data)
        borrow_record = response.json()
        log_data("Response Body", borrow_record)
        print(f"Outcome: Status Code {response.status_code}")
        assert response.status_code == 200
        assert borrow_record["book_id"] == book_id
        
        # 5. Check Stats (Reports Module)
        log_step("VERIFY STATS")
        response = await ac.get("/reports/stats")
        stats = response.json()
        log_data("Current Stats", stats)
        assert stats["active_borrows"] == 1
        
        # 6. Return the book
        log_step("RETURN BOOK")
        borrow_id = borrow_record["id"]
        print(f"Returning Borrow Record ID: {borrow_id}")
        response = await ac.post(f"/library/borrow/return/{borrow_id}")
        log_data("Response Body", response.json())
        print(f"Outcome: Status Code {response.status_code}")
        assert response.status_code == 200
        assert response.json()["fine_amount"] == 0.0

@pytest.mark.asyncio
async def test_borrow_unavailable_book():
    """Negative Test: Attempt to borrow a book with 0 copies."""
    log_step("NEGATIVE TEST: BORROW UNAVAILABLE")
    # Fixed typo: changed BASE_url to BASE_URL
    async with AsyncClient(transport=ASGITransport(app=app), base_url=BASE_URL) as ac:
        borrow_data = {"user_id": 999, "book_id": 999}
        log_data("Request Payload (Invalid)", borrow_data)
        response = await ac.post("/library/borrow/", json=borrow_data)
        log_data("Error Response Body", response.json())
        print(f"Outcome: Status Code {response.status_code}")
        assert response.status_code == 400

if __name__ == "__main__":
    import asyncio
    asyncio.run(test_end_to_end_library_workflow())