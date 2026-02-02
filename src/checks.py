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

def validate_schema(df, expected_columns):
    """
    Validate that expected columns exist in the dataset.
    """
    missing = [col for col in expected_columns if col not in df.columns]
    return {
        "missing_columns": missing,
        "valid": len(missing) == 0
    }
