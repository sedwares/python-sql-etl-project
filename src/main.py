from src.extract import extract_sales_data
from src.load import load_sales_data
from src.logging_config import logger, setup_logging
from src.transform import transform_sales_data


RAW_SALES_FILE_PATH = "data/raw/sales_raw.csv"


def run_pipeline() -> None:
    """
    Run the batch ETL pipeline from raw CSV to PostgreSQL.
    """

    logger.info("Starting batch ETL pipeline")

    raw_df = extract_sales_data(RAW_SALES_FILE_PATH)

    transformed_df = transform_sales_data(raw_df)

    load_sales_data(transformed_df)

    logger.info("Batch ETL pipeline completed successfully")


if __name__ == "__main__":
    setup_logging()

    try:
        run_pipeline()
    except Exception:
        logger.exception("Batch ETL pipeline failed")
        raise