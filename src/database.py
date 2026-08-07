from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine

from src.config import settings
from src.logging_config import logger


def get_database_url() -> str:
    """
    Build the PostgreSQL database URL from application settings.
    """

    return (
        f"postgresql+psycopg2://"
        f"{settings.POSTGRES_USER}:"
        f"{settings.POSTGRES_PASSWORD}@"
        f"{settings.POSTGRES_HOST}:"
        f"{settings.POSTGRES_PORT}/"
        f"{settings.POSTGRES_DB}"
    )


def get_engine() -> Engine:
    """
    Create a SQLAlchemy engine for PostgreSQL.
    """

    database_url = get_database_url()

    engine = create_engine(database_url)

    return engine


def test_connection() -> None:
    """
    Test the database connection by running a simple query.
    """

    engine = get_engine()

    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        value = result.scalar()

    if value == 1:
        logger.info("Database connection successful")
    else:
        raise ConnectionError("Database connection test failed")
