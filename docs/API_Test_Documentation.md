# Playwright API Test Documentation

The JavaScript Playwright suite tests the FastAPI application over HTTP using Playwright's `request` fixture. It starts a dedicated Uvicorn server and points it at a temporary SQLite database, keeping tests isolated from the development `library.db`.

## Run

Activate the Python virtual environment, install dependencies, and run:

```bash
npm install
npm test
```

The test server listens on port `8765`. No browser installation is needed because these are API tests.

## Coverage

- API documentation and OpenAPI route registration.
- Book creation, listing, deletion, duplicate ISBNs, and invalid input.
- User registration, listing, and duplicate membership IDs.
- Borrowing, due-date assignment, availability, and return behavior.
- Report response shapes for overdue books and library statistics.

Each test creates unique records. The test server uses a per-run temporary database that is removed during teardown.
