import json
from datetime import datetime
from pathlib import Path


def generate_report(
    source_file: str,
    missing: dict,
    duplicates: int,
    output_path: str | Path = "quality_report.json",
) -> dict:
    """
    Build and persist a structured data quality report.
    """
    report = {
        "meta": {
            "source_file": source_file,
            "generated_at": datetime.utcnow().isoformat() + "Z",
        },
        "checks": {
            "missing_values": missing,
            "duplicate_rows": duplicates,
        },
    }

    output_path = Path(output_path)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=4)

    return report
