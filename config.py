"""
Application configuration.
Reads values from environment variables (see .env.example).
"""
import os
from dotenv import load_dotenv

# Load variables from a .env file if present
load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    # Secret key used for sessions / CSRF tokens
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key-change-me")

    # Database
    DATABASE_URL = os.environ.get("DATABASE_URL")
    if not DATABASE_URL:
        DATABASE_URL = "sqlite:///" + os.path.join(BASE_DIR, "database", "college.db")
    elif DATABASE_URL.startswith("sqlite:///"):
        # Flask-SQLAlchemy resolves relative SQLite URLs from the instance
        # directory. Normalize our local relative path to the project root
        # so the database always lives in ./database/college.db.
        sqlite_path = DATABASE_URL[len("sqlite:///"):]
        if not os.path.isabs(sqlite_path):
            sqlite_path = os.path.abspath(os.path.join(BASE_DIR, sqlite_path))
        DATABASE_URL = "sqlite:///" + sqlite_path.replace(os.sep, "/")

    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Default admin credentials used ONLY by scripts/seed_database.py
    ADMIN_USERNAME = os.environ.get("ADMIN_USERNAME", "admin")
    ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD", "admin123")

    # NLP matching
    SIMILARITY_THRESHOLD = float(os.environ.get("SIMILARITY_THRESHOLD", "0.20"))

    # Session
    SESSION_COOKIE_HTTPONLY = True
    PERMANENT_SESSION_LIFETIME = 60 * 60 * 2  # 2 hours
