from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

# Default fallback so local dev works if .env missing
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://fastapi:fastapi@postgres:5432/iot")

# create sync engine (we're using sync SQLAlchemy here)
engine = create_engine(DATABASE_URL)

# session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# declarative base for models to inherit from
Base = declarative_base()

# Dependency for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
