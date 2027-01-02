import pandas as pd

# 1. Load raw data & dark store master
raw = pd.read_csv("orders_raw.csv")
stores = pd.read_csv("dark_stores.csv")
raw_rows = len(raw)

# 2. Remove exact duplicate rows
df = raw.drop_duplicates()
dups_removed = raw_rows - len(df)

# 3. Remove test records (customer_id = test_01)
df = df[df["customer_id"] != "test_01"]
tests_removed = (raw_rows - dups_removed) - len(df)

# 4. Standardize city spelling & add cluster via merge
df = df.drop(columns=["city"]).merge(stores, on="store_id", how="left")

# 5. Save cleaned file (keeping cancelled orders as required by A1 checkpoint)
df.to_csv("orders_clean.csv", index=False)

# 6. Print Reconciliation Table
clean_rows = len(df)
cancelled = (df["status"] == "cancelled").sum()
delivered = (df["status"] == "delivered").sum()

print("=== A1 Reconciliation Table ===")
print(f"Raw rows: {raw_rows}")
print(f"Exact duplicates removed: {dups_removed}")
print(f"Test records removed: {tests_removed}")
print(f"Rows after cleaning: {clean_rows}")
print(f"Cancelled orders: {cancelled}")
print(f"Delivered orders: {delivered}")
