from pathlib import Path

import pandas as pd

from src.logging_config import logger


def extract_sales_data(file_path: str) -> pd.DataFrame:
    """
    Extract sales data from a CSV file.

    Args:
        file_path: Path to the raw sales CSV file.

    Returns:
        A pandas DataFrame containing the extracted sales data.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is empty.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(
            f"Sales data file not found: {file_path}"
        )

    df = pd.read_csv(path)

    if df.empty:
        raise ValueError(
            f"Sales data file is empty: {file_path}"
        )

    logger.info(
        "Extracted %s rows from %s",
        len(df),
        file_path,
    )

    return df
