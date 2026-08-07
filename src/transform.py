import pandas as pd

from src.logging_config import logger


REQUIRED_COLUMNS = [
    "order_id",
    "order_date",
    "product",
    "quantity",
    "unit_price",
]


def validate_required_columns(df: pd.DataFrame) -> None:
    """
    Validate that all required columns exist in the DataFrame.
    """

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )


def transform_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean, validate, and enrich raw sales data.

    Args:
        df: Raw sales DataFrame.

    Returns:
        A transformed sales DataFrame ready for loading.

    Raises:
        ValueError: If required columns are missing or data quality checks fail.
    """

    validate_required_columns(df)

    transformed_df = df.copy()

    transformed_df["order_id"] = pd.to_numeric(
        transformed_df["order_id"],
        errors="raise",
    ).astype(int)

    transformed_df["order_date"] = pd.to_datetime(
        transformed_df["order_date"],
        errors="raise",
    ).dt.date

    transformed_df["product"] = (
        transformed_df["product"]
        .astype(str)
        .str.strip()
    )

    transformed_df["quantity"] = pd.to_numeric(
        transformed_df["quantity"],
        errors="raise",
    ).astype(int)

    transformed_df["unit_price"] = pd.to_numeric(
        transformed_df["unit_price"],
        errors="raise",
    ).round(2)

    if transformed_df[REQUIRED_COLUMNS].isnull().any().any():
        raise ValueError("Data contains null values in required columns")

    if transformed_df["order_id"].duplicated().any():
        raise ValueError("Duplicate order_id values found")

    if (transformed_df["quantity"] <= 0).any():
        raise ValueError("Quantity must be greater than zero")

    if (transformed_df["unit_price"] < 0).any():
        raise ValueError("Unit price cannot be negative")

    if (transformed_df["product"] == "").any():
        raise ValueError("Product name cannot be empty")

    transformed_df["total_amount"] = (
        transformed_df["quantity"] * transformed_df["unit_price"]
    ).round(2)

    logger.info(
        "Transformed %s sales records",
        len(transformed_df),
    )

    return transformed_df
