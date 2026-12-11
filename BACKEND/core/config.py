import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy.engine import URL

load_dotenv(dotenv_path=Path(__file__).resolve().parents[1] / ".env")


class Settings:
    PROJECT_NAME = "creaciones_vuela_db"
    PROJECT_VERSION = "4.0.0"
    POSTGRES_USER = os.getenv("POSTGRES_USER")
    POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD")
    POSTGRES_DB = os.getenv("POSTGRES_DB")
    POSTGRES_HOST = os.getenv("POSTGRES_HOST")
    POSTGRES_PORT = os.getenv("POSTGRES_PORT", "5432")

    DATABASE_URL = os.getenv("DATABASE_URL")
    if not DATABASE_URL:
        if not all((POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_DB, POSTGRES_HOST)):
            raise RuntimeError("Database configuration is missing")
        DATABASE_URL = URL.create(
            "postgresql",
            username=POSTGRES_USER,
            password=POSTGRES_PASSWORD,
            host=POSTGRES_HOST,
            port=int(POSTGRES_PORT),
            database=POSTGRES_DB,
        ).render_as_string(hide_password=False)


settings = Settings()
