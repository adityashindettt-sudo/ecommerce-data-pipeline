
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

files = sorted(RAW_DIR.glob("*.csv"))

if not files:
    raise FileNotFoundError("No CSV files found")

summary = []
column_details = []

print("Starting Data Exploration...")
print("=" * 60)

for file in files:

    df = pd.read_csv(file, low_memory=False)

    print(f"\nDataset: {file.name}")
    print(f"Rows: {len(df)}")
    print(f"Columns: {len(df.columns)}")
    print(f"Missing values: {df.isnull().sum().sum()}")
    print(f"Duplicate rows: {df.duplicated().sum()}")

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    summary.append({
        "dataset": file.name,
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum())
    })

    for column in df.columns:
        column_details.append({
            "dataset": file.name,
            "column": column,
            "data_type": str(df[column].dtype),
            "missing_values": int(df[column].isnull().sum()),
            "missing_percentage": round(
                df[column].isnull().mean() * 100, 2
            ),
            "unique_values": df[column].nunique()
        })

    print("-" * 60)

summary_df = pd.DataFrame(summary)
columns_df = pd.DataFrame(column_details)

summary_df.to_csv(
    REPORT_DIR / "data_quality_report.csv",
    index=False
)

columns_df.to_csv(
    REPORT_DIR / "column_quality_report.csv",
    index=False
)

print("\nTotal datasets:", len(files))
print("Total rows:", summary_df["rows"].sum())
print("Data Exploration Completed!")
print("Reports saved in reports folder.")
