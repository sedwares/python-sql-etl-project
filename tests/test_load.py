import pandas as pd
import pytest
from sqlalchemy import create_engine, text

from src.load import load_sales_data


def test_load_sales_data_success(monkeypatch):
    """
    Test that transformed sales data can be loaded into a database table.
    """

    engine = create_engine("sqlite:///:memory:")

    test_df = pd.DataFrame(
        {
            "order_id": [1, 2],
            "order_date": ["2024-01-01", "2024-01-02"],
            "product": ["Widget A", "Widget B"],
            "quantity": [2, 1],
            "unit_price": [10.0, 15.5],
            "total_amount": [20.0, 15.5],
        }
    )

    monkeypatch.setattr(
        "src.load.get_engine",
        lambda: engine,
    )

    monkeypatch.setattr(
        "src.load.TARGET_TABLE",
        "test_fact_sales",
    )

    load_sales_data(test_df, truncate=False)

    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT COUNT(*) FROM test_fact_sales")
        )
        row_count = result.scalar()

    assert row_count == 2


def test_load_sales_data_missing_required_column():
    """
    Test that load fails when required target columns are missing.
    """

    test_df = pd.DataFrame(
        {
            "order_id": [1],
            "order_date": ["2024-01-01"],
            "product": ["Widget A"],
            "quantity": [2],
            "unit_price": [10.0],
        }
    )

    with pytest.raises(ValueError, match="Missing required columns for load"):
        load_sales_data(test_df)
