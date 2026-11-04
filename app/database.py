# File: app/database.py
# Description: Handles SQLAlchemy engine and session creation.
# Updated to SQLAlchemy 2.0 standards to remove deprecation warnings.

import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

SQLALCHEMY_DATABASE_URL = os.getenv(
    "LIBRARY_DATABASE_URL", "sqlite:///./library.db"
)

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Updated: Using sqlalchemy.orm.declarative_base directly
Base = declarative_base()


def get_db():
    """Dependency to get the database session in routes."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
