from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Menggunakan SQLite sesuai ketentuan minimal 
SQLALCHEMY_DATABASE_URL = "sqlite:///./pet_adoption.db"

# engine untuk koneksi database
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Class untuk session database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class untuk mendefinisikan model [cite: 48]
Base = declarative_base()

# Dependency untuk mendapatkan session database di endpoint
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()