import sqlite3
from typing import Iterable, Tuple

DB_NAME = "sales.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def create_sales_table():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS sales (
                order_id INTEGER PRIMARY KEY,
                order_date TEXT,
                product TEXT,
                quantity INTEGER,
                unit_price REAL,
                total_revenue REAL
            );
            """
        )
        conn.commit()


def insert_rows(rows: Iterable[Tuple]):
    with get_connection() as conn:
        conn.executemany(
            """
            INSERT OR REPLACE INTO sales
            (order_id, order_date, product, quantity, unit_price, total_revenue)
            VALUES (?, ?, ?, ?, ?, ?);
            """,
            rows,
        )
        conn.commit()
