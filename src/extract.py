
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "raw"

files = sorted(DATA_DIR.glob("*.csv"))

if not files:
    raise FileNotFoundError("No CSV files found")

print("Starting Data Extraction...")
print("-" * 50)

total_rows = 0

for file in files:
    df = pd.read_csv(file)

    print(f"\nDataset: {file.name}")
    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    total_rows += len(df)

print("\n" + "-" * 50)
print(f"Total files extracted: {len(files)}")
print(f"Total rows extracted: {total_rows}")
print("Data Extraction Successful!")
