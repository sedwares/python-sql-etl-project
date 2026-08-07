import logging

from src.config import settings


def setup_logging():
    """
    Configure application logging.
    """

    logging.basicConfig(
        level=settings.LOG_LEVEL,
        format=(
            "%(asctime)s "
            "%(levelname)s "
            "%(name)s "
            "%(message)s"
        ),
    )


logger = logging.getLogger("etl_pipeline")
