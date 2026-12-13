
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"
REPORT_DIR = BASE_DIR / "reports"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

files = sorted(RAW_DIR.glob("*.csv"))

if not files:
    raise FileNotFoundError("No CSV files found")

deduplicate_files = {
    "olist_customers_dataset.csv",
    "olist_geolocation_dataset.csv",
    "olist_orders_dataset.csv",
    "olist_products_dataset.csv",
    "olist_sellers_dataset.csv",
    "product_category_name_translation.csv"
}

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
    "shipping_limit_date",
    "review_creation_date",
    "review_answer_timestamp"
]

cleaning_report = []

print("Starting Data Cleaning...")
print("=" * 60)

for file in files:

    df = pd.read_csv(file, low_memory=False)

    original_rows = len(df)
    missing_before = int(df.isna().sum().sum())
    duplicates_before = int(df.duplicated().sum())

    # Standardize column names
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    # Clean text columns
    text_columns = df.select_dtypes(
        include=["object", "string"]
    ).columns

    for column in text_columns:
        df[column] = df[column].str.strip()
        df[column] = df[column].replace("", pd.NA)

    # Remove selected exact duplicates
    if file.name in deduplicate_files:
        df = df.drop_duplicates()

    # Convert date columns
    invalid_dates = 0

    for column in date_columns:
        if column in df.columns:
            original = df[column].copy()

            df[column] = pd.to_datetime(
                df[column],
                errors="coerce"
            )

            invalid_dates += int(
                (original.notna() & df[column].isna()).sum()
            )

    # Standardize ZIP codes
    for column in df.columns:
        if "zip_code_prefix" in column:
            df[column] = (
                df[column]
                .astype("Int64")
                .astype("string")
                .str.zfill(5)
            )

    # Save cleaned CSV
    df.to_csv(
        PROCESSED_DIR / file.name,
        index=False
    )

    cleaning_report.append({
        "dataset": file.name,
        "original_rows": original_rows,
        "cleaned_rows": len(df),
        "removed_rows": original_rows - len(df),
        "duplicates_before": duplicates_before,
        "duplicates_after": int(df.duplicated().sum()),
        "missing_before": missing_before,
        "missing_after": int(df.isna().sum().sum()),
        "invalid_dates": invalid_dates
    })

    print(f"\nDataset: {file.name}")
    print(f"Original rows: {original_rows}")
    print(f"Cleaned rows: {len(df)}")
    print(f"Removed rows: {original_rows - len(df)}")
    print(f"Invalid dates: {invalid_dates}")
    print("-" * 60)

report = pd.DataFrame(cleaning_report)

report.to_csv(
    REPORT_DIR / "cleaning_report.csv",
    index=False
)

print("\nTotal files cleaned:", len(files))
print("Total original rows:", report["original_rows"].sum())
print("Total cleaned rows:", report["cleaned_rows"].sum())
print("Total removed rows:", report["removed_rows"].sum())

print("\nData Cleaning Completed Successfully!")
