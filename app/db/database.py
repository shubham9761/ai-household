import os

from dotenv import load_dotenv

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

# ==========================================
# LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

print("Database configuration loaded.")

# ==========================================
# DATABASE ENGINE
# ==========================================

engine = create_engine(

    DATABASE_URL,

    pool_pre_ping=True,

    pool_recycle=300,

    pool_size=5,

    max_overflow=10

)

# ==========================================
# SESSION FACTORY
# ==========================================

SessionLocal = sessionmaker(

    autocommit=False,

    autoflush=False,

    expire_on_commit=False,

    bind=engine

)

# ==========================================
# SQLALCHEMY BASE CLASS
# ==========================================

Base = declarative_base()

# ==========================================
# DATABASE DEPENDENCY
# ==========================================

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()