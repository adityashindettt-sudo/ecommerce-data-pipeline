
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "processed"

orders = pd.read_csv(
    DATA_DIR / "olist_orders_dataset.csv"
)

items = pd.read_csv(
    DATA_DIR / "olist_order_items_dataset.csv"
)

payments = pd.read_csv(
    DATA_DIR / "olist_order_payments_dataset.csv"
)

reviews = pd.read_csv(
    DATA_DIR / "olist_order_reviews_dataset.csv"
)

checks = {
    "Missing order IDs":
        orders["order_id"].isna().sum(),

    "Duplicate order IDs":
        orders["order_id"].duplicated().sum(),

    "Negative product prices":
        (items["price"] < 0).sum(),

    "Negative freight values":
        (items["freight_value"] < 0).sum(),

    "Negative payment values":
        (payments["payment_value"] < 0).sum(),

    "Invalid review scores":
        (~reviews["review_score"].between(1, 5)).sum(),

    "Duplicate order item keys":
        items.duplicated(
            subset=["order_id", "order_item_id"]
        ).sum(),

    "Duplicate payment keys":
        payments.duplicated(
            subset=["order_id", "payment_sequential"]
        ).sum(),

    "Order items without matching orders":
        (~items["order_id"].isin(orders["order_id"])).sum(),

    "Payments without matching orders":
        (~payments["order_id"].isin(orders["order_id"])).sum()
}

print("DATA VALIDATION REPORT")
print("=" * 60)

results = []

for name, count in checks.items():

    status = "PASS" if count == 0 else "WARNING"

    print(f"{name}: {count} [{status}]")

    results.append({
        "check": name,
        "invalid_records": int(count),
        "status": status
    })

report = pd.DataFrame(results)

report.to_csv(
    BASE_DIR / "reports" / "validation_report.csv",
    index=False
)

print("=" * 60)

print("Total checks:", len(checks))
print("Passed checks:", (report["status"] == "PASS").sum())
print("Warnings:", (report["status"] == "WARNING").sum())

print("Data Validation Completed!")
