import pandas as pd
import pytest

from src.transform import transform_sales_data


def test_transform_sales_data_success():
    """
    Test that valid raw sales data is cleaned and enriched correctly.
    """

    raw_df = pd.DataFrame(
        {
            "order_id": [1, 2],
            "order_date": ["2024-01-01", "2024-01-02"],
            "product": [" Widget A ", "Widget B"],
            "quantity": [2, 1],
            "unit_price": [10.0, 15.5],
        }
    )

    transformed_df = transform_sales_data(raw_df)

    assert len(transformed_df) == 2
    assert "total_amount" in transformed_df.columns
    assert transformed_df.loc[0, "product"] == "Widget A"
    assert transformed_df.loc[0, "total_amount"] == 20.0
    assert transformed_df.loc[1, "total_amount"] == 15.5


def test_transform_sales_data_missing_required_column():
    """
    Test that missing required columns raise a ValueError.
    """

    raw_df = pd.DataFrame(
        {
            "order_id": [1],
            "order_date": ["2024-01-01"],
            "product": ["Widget A"],
            "quantity": [2],
        }
    )

    with pytest.raises(ValueError, match="Missing required columns"):
        transform_sales_data(raw_df)


def test_transform_sales_data_duplicate_order_id():
    """
    Test that duplicate order IDs are rejected.
    """

    raw_df = pd.DataFrame(
        {
            "order_id": [1, 1],
            "order_date": ["2024-01-01", "2024-01-02"],
            "product": ["Widget A", "Widget B"],
            "quantity": [2, 1],
            "unit_price": [10.0, 15.5],
        }
    )

    with pytest.raises(ValueError, match="Duplicate order_id"):
        transform_sales_data(raw_df)


def test_transform_sales_data_invalid_quantity():
    """
    Test that non-positive quantities are rejected.
    """

    raw_df = pd.DataFrame(
        {
            "order_id": [1],
            "order_date": ["2024-01-01"],
            "product": ["Widget A"],
            "quantity": [0],
            "unit_price": [10.0],
        }
    )

    with pytest.raises(ValueError, match="Quantity must be greater than zero"):
        transform_sales_data(raw_df)


def test_transform_sales_data_negative_unit_price():
    """
    Test that negative unit prices are rejected.
    """

    raw_df = pd.DataFrame(
        {
            "order_id": [1],
            "order_date": ["2024-01-01"],
            "product": ["Widget A"],
            "quantity": [2],
            "unit_price": [-10.0],
        }
    )

    with pytest.raises(ValueError, match="Unit price cannot be negative"):
        transform_sales_data(raw_df)
