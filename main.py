from pathlib import Path
from src.loader import load_csv
from src.checks import missing_values, duplicate_rows
from src.reporter import generate_report


DATA_PATH = Path("data/sample.csv")
REPORT_PATH = Path("quality_report.json")


def print_summary(missing: dict, duplicates: int) -> None:
    print("\n📊 DATA QUALITY SUMMARY")
    print("-" * 30)

    print("Missing Values:")
    for col, count in missing.items():
        print(f"  {col}: {count}")

    print(f"\nDuplicate Rows: {duplicates}")
    print("-" * 30)


def main():
    df = load_csv(DATA_PATH)

    missing = missing_values(df)
    duplicates = duplicate_rows(df)

    print_summary(missing, duplicates)

    generate_report(
        source_file=DATA_PATH.name,
        missing=missing,
        duplicates=duplicates,
        output_path=REPORT_PATH,
    )

    print(f"\n✅ Report generated: {REPORT_PATH}")


if __name__ == "__main__":
    main()
