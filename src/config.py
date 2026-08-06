import os
from dotenv import load_dotenv


load_dotenv()


class Settings:
    """
    Application configuration settings.

    Values are loaded from environment variables.
    """

    POSTGRES_HOST = os.getenv(
        "POSTGRES_HOST",
        "localhost"
    )

    POSTGRES_PORT = int(
        os.getenv(
            "POSTGRES_PORT",
            5432
        )
    )

    POSTGRES_DB = os.getenv(
        "POSTGRES_DB",
        "sales_db"
    )

    POSTGRES_USER = os.getenv(
        "POSTGRES_USER",
        "etl_user"
    )

    POSTGRES_PASSWORD = os.getenv(
        "POSTGRES_PASSWORD",
        "password"
    )

    LOG_LEVEL = os.getenv(
        "LOG_LEVEL",
        "INFO"
    )


settings = Settings()
