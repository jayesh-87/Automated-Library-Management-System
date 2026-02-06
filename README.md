# Automated Library Management System

A robust, backend-driven Automated Library Management System built with Python and FastAPI. This project focuses on core library workflows, business logic automation, and a comprehensive multi-layered testing strategy.

## Project Overview

This system manages the daily operations of a library, including inventory management, user registration, and a complete borrow and return cycle. It features automated fine calculation for overdue books and administrative reporting for real-time library statistics.

## Key Features

Book Management: Add, list, and delete books with ISBN tracking.

User Management: Register members with unique membership IDs.

Automated Borrowing: Real-time availability checks and 14-day due date assignment.

Fine Calculation: Automated penalty of 5 units per day for overdue returns.

Admin Reporting: Dedicated endpoints for overdue books and overall library health statistics.

Automated Testing Suite:

Unit Tests: Validate business logic in isolation.

API Tests: End-to-end integration testing using asynchronous clients.

UI Tests: Browser automation using Selenium targeting the Swagger documentation.

## Tech Stack

Component | Technology
--- | ---
Backend | FastAPI
Language | Python 3.10+
Database | SQLite
ORM | SQLAlchemy
Data Validation | Pydantic V2
Testing | pytest, httpx, Selenium

## Project Structure

Automated-Library-Management-System/
├── app/
│   ├── routes/              # API Endpoints (Books, Users, Borrow, Reports)
│   ├── services/            # Business Logic (library_service.py)
│   ├── database.py          # Database Engine and Session configuration
│   ├── main.py              # Application Entry Point
│   ├── models.py            # SQLAlchemy Database Models
│   └── schemas.py           # Pydantic Data Models
├── Selenium/                # UI Automation (POM based)
│   ├── base_driver.py
│   ├── book_page.py
│   └── test_library_ui.py
├── tests/                   # Automated Test Suite
│   ├── test_api.py          # Integration and API tests
│   └── test_library_logic.py# Logic and Unit tests
├── docs/                    # Test documentation (API and Unit)
├── requirements.txt         # Dependencies
└── library.db               # SQLite database (auto-generated)

## Setup and Installation

### Clone the Repository

git clone <repository-url>
cd Automated-Library-Management-System

### Create Virtual Environment

python -m venv .venv
# Windows
.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate

### Install Dependencies

pip install -r requirements.txt

## Running the Application

Start the server using uvicorn:

uvicorn app.main:app --reload

API URL: http://127.0.0.1:8000

Interactive Docs (Swagger): http://127.0.0.1:8000/docs

## Running Tests

### Unit Tests

Validates the internal logic of fine calculations and availability.

python -m pytest -s tests/test_library_logic.py

### API Integration Tests

Tests the full system flow (Add, Register, Borrow, Return).

python -m pytest -s tests/test_api.py

### UI Automation (Selenium)

Requires the server to be running and Chrome and Chromedriver installed.

python -m Selenium.test_library_ui

## Author

Jayesh Solanke
