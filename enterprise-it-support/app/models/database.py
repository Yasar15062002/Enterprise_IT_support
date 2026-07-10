from pathlib import Path
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Project root
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Create data folder if it doesn't exist
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

# Database file
DB_PATH = DATA_DIR / "support.db"

DATABASE_URL = f"sqlite:///{DB_PATH}"

print("Database Path:", DB_PATH)

engine = create_engine(
    DATABASE_URL,
    echo=False
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)