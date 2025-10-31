
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv
from pathlib import Path
import logging
from urllib.parse import urlparse, urlunparse

# Load .env from the server package directory first (so running uvicorn from repo root still works)
here = Path(__file__).resolve().parent
dotenv_path = here / ".env"
if dotenv_path.exists():
    load_dotenv(dotenv_path=dotenv_path)
else:
    # fallback to default behavior (load from CWD)
    load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dev.db")

# Log which database URL we're using (helps debug when writes go to SQLite instead of MySQL)
# Mask password when logging to avoid leaking credentials in logs
try:
    parsed = urlparse(DATABASE_URL)
    if parsed.username and parsed.password:
        # build a masked netloc replacing the password with ****
        # parsed.netloc is like 'user:pass@host:port'
        masked_netloc = parsed.netloc.replace(parsed.password, "****")
        masked = urlunparse(parsed._replace(netloc=masked_netloc))
    else:
        masked = DATABASE_URL
except Exception:
    masked = DATABASE_URL

logging.getLogger(__name__).info("Using DATABASE_URL=%s", masked)

# Provide driver-specific connect args for SQLite; other DBs (MySQL/Postgres) don't need this
connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    # SQLite in-memory/file DB used in multiple threads needs this flag
    connect_args = {"check_same_thread": False}

# pool_pre_ping=True helps with MySQL connections that may be dropped by the server
engine = create_engine(
    DATABASE_URL,
    connect_args=connect_args,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def init_db():
    # Import models so that they are registered with Base.metadata
    from . import models  # noqa: F401
    Base.metadata.create_all(bind=engine)
