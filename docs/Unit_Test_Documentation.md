# Automated Library Management System

A production-ready Automated Library Management System built with Python and FastAPI. This project demonstrates modern backend architecture, CRUD operations, business logic automation (fines/borrowing), and a robust multi-layered testing framework (Unit and API integration).

## Features

Book Management: Full CRUD operations for library inventory.

User Registration: Register users with unique membership IDs.

Automated Borrowing: Real-time availability checks and duplicate borrow prevention.

Smart Returns: Automatic fine calculation ($5.0/day) based on due dates.

Admin Reporting: Real-time stats and overdue book tracking.

Automated Testing:

Unit Tests: Logic validation for fines and dates.

API Tests: Integration testing using httpx.

## Tech Stack

Component | Technology
--- | ---
Language | Python 3.10+
Framework | FastAPI
Database | SQLite
ORM | SQLAlchemy
Validation | Pydantic V2
Testing | pytest, httpx

## Project Structure

Automated-Library-Management-System/
├── app/
│   ├── routes/              # API Endpoints (Books, Users, Borrow, Reports)
│   ├── services/            # Business Logic (Fine calculation, Borrowing)
│   ├── database.py          # SQLAlchemy Engine & Session setup
│   ├── main.py              # FastAPI Application entry point
│   ├── models.py            # Database Table definitions
│   └── schemas.py           # Pydantic Data Models
├── tests/
│   ├── test_api.py          # Asynchronous API Integration tests
│   └── test_library_logic.py# Logic-specific Unit tests
├── docs/
│   └── UNIT_TEST_DOCS.md    # Detailed Unit Test design documentation
├── library.db               # SQLite Database (generated on start)
├── requirements.txt         # Project dependencies
└── README.md                # Project documentation

## Setup & Installation

### 1. Clone the repository

git clone <your-repo-url>
cd Automated-Library-Management-System

### 2. Create and activate virtual environment

python -m venv .venv
# Windows
.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate

### 3. Install dependencies

pip install -r requirements.txt

## Running the Application

Start the FastAPI server using Uvicorn:

uvicorn app.main:app --reload

API URL: http://127.0.0.1:8000

Swagger Documentation: http://127.0.0.1:8000/docs

## Running Tests

Ensure your virtual environment is active.

### 1. Unit Tests (Logic Only)

Validates fine calculations and borrowing rules.

python -m pytest -s tests/test_library_logic.py

### 2. API Integration Tests

Tests the full workflow: Add Book -> Register User -> Borrow -> Return.

python -m pytest -s tests/test_api.py

## API Summary

Endpoint | Method | Description
--- | --- | ---
/books/ | POST | Add a new book to inventory
/users/ | POST | Register a new library member
/library/borrow/ | POST | Borrow a book (14-day limit)
/library/borrow/return/{id} | POST | Return a book and calculate fines
/reports/overdue | GET | List all overdue borrow records
/reports/stats | GET | System-wide library statistics

## License

This project is for educational and SDET evaluation purposes.

Author: Jayesh Solanke
