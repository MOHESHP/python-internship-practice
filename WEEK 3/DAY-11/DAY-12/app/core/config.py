import os
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")


if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is missing from .env")

if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is missing from .env")
