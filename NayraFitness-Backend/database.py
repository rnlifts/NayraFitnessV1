

# Imports - bring in all required libraries | section1
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Load .env file - reads your DATABASE_URL from .env | section2
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# Engine - creates connection to PostgreSQL | section3
engine = create_engine(DATABASE_URL)

# Session - handles database operations (query, insert, delete) | section4
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base - all models will inherit from this | section5
Base = declarative_base()

# get_db - gives database session to each API request | section6
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
# Test Connection - checks if database is connected | section7
try:
    with engine.connect() as connection:
        print("✅ Database connected successfully!")
except Exception as e:
    print(f"❌ Database connection failed: {e}")
