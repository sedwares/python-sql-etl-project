import pandas as pd
from pathlib import Path
from db import create_sales_table, insert_rows


DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def extract() -> pd.DataFrame:
    path = DATA_DIR / "sales_raw.csv"
    df = pd.read_csv(path)
    return df


def transform(df: pd.DataFrame) -> pd.DataFrame:
    # Basic cleaning
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["total_revenue"] = df["quantity"] * df["unit_price"]
    return df


def load(df: pd.DataFrame):
    create_sales_table()
    rows = [
        (
            int(row.order_id),
            row.order_date.strftime("%Y-%m-%d"),
            row.product,
            int(row.quantity),
            float(row.unit_price),
            float(row.total_revenue),
        )
        for _, row in df.iterrows()
    ]
    insert_rows(rows)


def run_sample_query():
    import sqlite3

    conn = sqlite3.connect("sales.db")
    q = """
    SELECT product, SUM(total_revenue) AS total_revenue
    FROM sales
    GROUP BY product
    ORDER BY total_revenue DESC;
    """
    print("Total revenue by product:")
    for row in conn.execute(q):
        print(row)
    conn.close()


def main():
    df_raw = extract()
    df_clean = transform(df_raw)
    load(df_clean)
    run_sample_query()


if __name__ == "__main__":
    main()
