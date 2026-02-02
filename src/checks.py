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

def outlier_count(df):
    """
    Count outliers per numeric column using IQR.
    """
    outliers = {}

    for col in df.select_dtypes(include="number").columns:
        q1 = df[col].quantile(0.25)
        q3 = df[col].quantile(0.75)
        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        count = ((df[col] < lower) | (df[col] > upper)).sum()
        outliers[col] = int(count)

    return outliers

