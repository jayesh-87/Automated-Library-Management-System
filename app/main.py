from fastapi import FastAPI
from app.routes import books, users, borrow, reports
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Automated Library Management System")


@app.get("/")
def root():
    return {
        "message": "Automated Library Management System API",
        "docs": "/docs",
    }


app.include_router(books.router, prefix="/books", tags=["Books"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(borrow.router, prefix="/library", tags=["Borrow & Return"])
app.include_router(reports.router, prefix="/reports", tags=["Reports"])
