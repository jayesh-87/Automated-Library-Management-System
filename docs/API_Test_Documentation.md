# API Test Documentation: Integration and End-to-End Workflows

This document provides a detailed overview of the API testing strategy implemented for the Automated Library Management System, focusing on the integration of multiple modules and endpoint validation using httpx.

## 1. Requirements Analysis

The API tests validate the communication between the FastAPI routing layer, the business logic services, and the persistence layer (SQLite). The following requirements are covered:

Endpoint Connectivity: All registered routes must be reachable and return valid HTTP status codes.

Data Integrity: Data sent via POST requests must be correctly stored and retrievable via GET requests.

Workflow Orchestration: Real-world sequences (like borrowing then returning) must maintain state consistency.

Error Handling: The system must return appropriate 4xx errors for invalid IDs or out-of-stock scenarios.

Dynamic IDs: The tests must handle dynamic database IDs (Primary Keys) by fetching them from one response and using them in the next.

## 2. Test Planning

### Objective

To ensure that all system components (Routes, Services, Models) work together correctly under simulated HTTP traffic and that the API contract is respected.

### Scope

Modules:
- app/routes/books.py
- app/routes/users.py
- app/routes/borrow.py
- app/routes/reports.py

Testing Level: Integration and End-to-End (E2E).

### Tools and Environment

Framework: pytest with pytest-asyncio.

Client: httpx.AsyncClient using ASGITransport (No external server required).

Isolation: Tests run against the application instance in memory, though they persist data to the configured SQLite database.

## 3. Test Case Design

The API tests are designed to follow logical user journeys and catch edge cases in communication.

### 3.1 End-to-End Library Workflow

This test validates the "Happy Path" journey of a book entering the system until it is returned.

Step | Action | Endpoint | Expected Result | Validation
--- | --- | --- | --- | ---
1 | Create Book | POST /books/ | 200 OK | Check success message
2 | Create User | POST /users/ | 200 OK | Check success message
3 | Fetch ID | GET /books/ | 200 OK | Extract id of the created book
4 | Borrow | POST /library/borrow/ | 200 OK | Verify book_id matches
5 | Verify Stats | GET /reports/stats | 200 OK | active_borrows must be 1
6 | Return | POST /library/borrow/return/{id} | 200 OK | fine_amount must be 0.0

### 3.2 Negative Scenarios and Edge Cases

TC_API_NEG_01 (Unavailable Book)

Scenario:
Attempting to borrow using non-existent user_id or book_id.

Input:
{"user_id": 999, "book_id": 999}

Expected Result:
400 Bad Request.

Assertion:
Verify error detail: "Book not available or not found."

## 4. Execution and Debugging

The API tests utilize verbose logging to provide visibility into the HTTP lifecycle:

Request Payload: Shows the JSON object being sent to the API.

Response Body: Displays the JSON returned by the server (useful for seeing generated IDs).

Outcome: Prints the final HTTP Status Code.

### Execution Command

python -m pytest -s tests/test_api.py

## 5. Maintenance

When adding new API features:

Update the test_end_to_end_library_workflow to include the new endpoint if it is part of the standard journey.

Add a new async def function for specific feature isolation or complex error scenarios.
