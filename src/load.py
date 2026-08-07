import pandas as pd

from src.database import get_engine
from src.logging_config import logger


TARGET_TABLE = "fact_sales"

TARGET_COLUMNS = [
    "order_id",
    "order_date",
    "product",
    "quantity",
    "unit_price",
    "total_amount",
]


def load_sales_data(df: pd.DataFrame) -> None:
    """
    Load transformed sales data into the PostgreSQL fact_sales table.

    Args:
        df: Transformed sales DataFrame ready for loading.

    Raises:
        ValueError: If required target columns are missing.
    """

    missing_columns = [
        column for column in TARGET_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns for load: {missing_columns}"
        )

    load_df = df[TARGET_COLUMNS].copy()

    engine = get_engine()

    load_df.to_sql(
        name=TARGET_TABLE,
        con=engine,
        if_exists="append",
        index=False,
    )

    logger.info(
        "Loaded %s records into %s",
        len(load_df),
        TARGET_TABLE,
    )
