import os
from datetime import timedelta


class Config:
    # Origin(s) allowed to call the API. "*" is fine for local dev; set it to
    # your real frontend URL in production.
    FRONTEND_ORIGIN = os.environ.get("FRONTEND_ORIGIN", "*")

    # Required by Flask-SQLAlchemy.
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///clubtracker.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Required by Flask-JWT-Extended.
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY", "dev-only-change-me")
    SECRET_KEY = JWT_SECRET_KEY
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=8)


class TestConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///test.db"
    JWT_SECRET_KEY = "test-only-secret"
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)
