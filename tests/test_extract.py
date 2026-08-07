import pandas as pd
import pytest

from src.extract import extract_sales_data


def test_extract_sales_data_success(tmp_path):
    """
    Test that a valid sales CSV file is extracted into a DataFrame.
    """

    test_file = tmp_path / "sales.csv"

    test_file.write_text(
        "order_id,order_date,product,quantity,unit_price\n"
        "1,2024-01-01,Widget A,2,10.0\n"
        "2,2024-01-02,Widget B,1,15.5\n"
    )

    df = extract_sales_data(str(test_file))

    assert isinstance(df, pd.DataFrame)
    assert len(df) == 2
    assert list(df.columns) == [
        "order_id",
        "order_date",
        "product",
        "quantity",
        "unit_price",
    ]


def test_extract_sales_data_file_not_found():
    """
    Test that a missing file raises FileNotFoundError.
    """

    with pytest.raises(FileNotFoundError):
        extract_sales_data("data/raw/missing_file.csv")


def test_extract_sales_data_empty_file(tmp_path):
    """
    Test that an empty CSV file raises ValueError.
    """

    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("")

    with pytest.raises(ValueError):
        extract_sales_data(str(empty_file))
