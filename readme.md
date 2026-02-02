# Data Quality Tool – Phase 1

A professional Python-based data quality tool that performs:

- CSV ingestion
- Missing value detection
- Duplicate row detection
- JSON report generation
- Console summary output

## Project Structure
- `src/` → core logic
- `data/` → sample dataset

## How to Run
```bash
python main.py


## Phase 2 – Merge Conflict Resolution

During Phase 2, a merge conflict occurred in `checks.py` because:
- The `main` branch added schema validation logic
- The `feature-outliers` branch added outlier detection logic

The conflict was resolved manually by keeping both features and removing Git conflict markers.
