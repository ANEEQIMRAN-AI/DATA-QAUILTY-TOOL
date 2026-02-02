import pandas as pd


def missing_values(df: pd.DataFrame) -> dict:
    """
    Return count of missing values per column.
    """
    return df.isnull().sum().to_dict()


def duplicate_rows(df: pd.DataFrame) -> int:
    """
    Return number of duplicate rows.
    """
    return int(df.duplicated().sum())
