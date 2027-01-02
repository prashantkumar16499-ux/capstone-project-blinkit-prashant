# -*- coding: utf-8 -*-
import csv, math, random
from datetime import date, timedelta

rng = random.Random(2608)
u = rng.random
def gauss(): return math.sqrt(-2 * math.log(1 - u())) * math.cos(2 * math.pi * u())
def pick(items, weights):
    t, acc = u() * sum(weights), 0.0
    for it, w in zip(items, weights):
        acc += w
        if t < acc: return it
    return items[-1]

STORES = [(f"S{2 * i + k + 1:02d}", city, cl)
          for i, (city, cl) in enumerate([("Mumbai", "Andheri West"), ("Mumbai", "Powai"), ("Mumbai", "Bandra"),
                                          ("Mumbai", "Lower Parel"), ("Bengaluru", "Koramangala"),
                                          ("Bengaluru", "HSR Layout"), ("Bengaluru", "Indiranagar"),
                                          ("Bengaluru", "Whitefield")]) for k in (0, 1)]
with open("dark_stores.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["store_id", "city", "cluster"]); w.writerows(STORES)

CATS = ["Grocery & Staples", "Fruits & Vegetables", "Dairy & Bakery",
        "Snacks & Beverages", "Ice Cream & Frozen", "Personal Care & Household"]
HOURS = list(range(7, 24))
HOUR_W = [2, 4, 5, 4, 3, 4, 4, 3, 3, 3, 4, 6, 9, 10, 8, 5, 3]
SPELL = {"Mumbai": ["Mumbai", "mumbai", "Mumbai "], "Bengaluru": ["Bengaluru", "Bangalore", "bengaluru"]}

rows, n_id = [], 100000
for d in range(28):                                   # 2 Nov 2026 (Mon) to 29 Nov 2026
    day = date(2026, 11, 2) + timedelta(days=d)
    week = d // 7 + 1
    hw = [x * (1 + 0.12 * (week - 1)) if 19 <= h <= 21 else x for h, x in zip(HOURS, HOUR_W)]
    for _ in range(int(700 * (1.15 if day.weekday() >= 5 else 1.0))):
        n_id += 1
        sid, city, cluster = STORES[int(u() * 16)]
        hour = pick(HOURS, hw)
        cw = [30, 18, 16, 18, 8, 10]
        if hour >= 20: cw[4] *= 3
        if hour <= 10: cw[1] *= 2
        cat = pick(CATS, cw)
        ts = f"{day.isoformat()} {hour:02d}:{int(u() * 60):02d}:{int(u() * 60):02d}"
        dist = 0.8 + 1.7 * u() if cluster == "Whitefield" else 0.3 + 1.5 * u() ** 1.4
        prep = 3.0 * math.exp(0.45 * gauss())
        if 19 <= hour <= 21:
            prep *= 1 + (0.45 + 0.08 * (week - 1)) * (1.2 if city == "Mumbai" else 1.0)
        if city == "Mumbai" and cat == "Fruits & Vegetables":
            prep += 1.5
        mins = round(prep + max(0.8, 2.3 * dist + 0.8 * gauss()) + 1.0, 1)
        cancelled = u() < 0.03
        items = 1 + int(u() * 10)
        value = int(round(120 * math.exp(0.5 * gauss()) * (1 + 0.35 * items) / 5) * 5)
        rows.append([f"QC{n_id}", f"C{1000 + int(u() * 6000)}", sid, SPELL[city][int(u() * 3)], ts, cat,
                     items, value, round(dist, 2), "" if cancelled else mins,
                     "cancelled" if cancelled else "delivered"])
dups = [list(rows[int(u() * len(rows))]) for _ in range(240)]               # exact duplicate rows
tests = [[f"QCT{i + 1:03d}", "test_01", "S01", "test", f"2026-11-{10 + i % 10:02d} 11:{i:02d}:00",
          "Grocery & Staples", 1, 100, 0.5, 1.0, "delivered"] for i in range(30)]   # test records
allrows = rows + dups + tests
for i in range(len(allrows) - 1, 0, -1):                                    # seeded shuffle
    j = int(u() * (i + 1)); allrows[i], allrows[j] = allrows[j], allrows[i]
with open("orders_raw.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["order_id", "customer_id", "store_id", "city", "order_ts", "category", "items",
                "order_value_inr", "distance_km", "delivery_minutes", "status"])
    w.writerows(allrows)
print(len(allrows), "rows written")

import pandas as pd

df=pd.read_csv("dark_stores.csv")

df.head()

df.drop_duplicates()

print(df.columns)

pd.read_csv('orders_raw.csv')

orders=pd.read_csv('orders_raw.csv')

orders.head()

orders=orders.drop_duplicates()

orders=orders[orders['status']!='cancelled']

orders.head()

# Commented out IPython magic to ensure Python compatibility.
# %%writefile clean.py
# import pandas as pd
# orders=pd.read_csv('orders_raw.csv')
# orders=orders.drop_duplicates()
# orders=orders[orders'status'!='cancelled']

stores=pd.read_csv('dark_stores.csv')

orders=pd.merge(orders,stores,on='store_id')

orders.to_csv('orders_clean.csv',index=False)

delivered = orders[orders['status'] == 'delivered']

comp_le = (delivered['delivery_minutes'] <= 10).mean() * 100
comp_lt = (delivered['delivery_minutes'] < 10).mean() * 100
exact_10 = (delivered['delivery_minutes'] == 10.0).sum()

print(f"Compliance (<= 10): {comp_le:.2f}%")
print(f"Compliance (< 10): {comp_lt:.2f}%")
print(f"Orders at exactly 10.0 min: {exact_10}")

import os
import pandas as pd

raw = pd.read_csv('orders_raw.csv')
stores = pd.read_csv('dark_stores.csv')
no_dup = raw.drop_duplicates()

print("Raw rows:", len(raw))
print("Exact duplicates:", raw.duplicated().sum())
print("After dedup:", len(no_dup))
print("Columns:", raw.columns.tolist())

if 'status' in no_dup.columns:
    print("Raw status:", no_dup['status'].value_counts(dropna=False).to_dict())
if 'city' in no_dup.columns:
    print("Raw cities:", sorted(no_dup['city'].astype(str).unique().tolist()))

missing_stores = set(no_dup['store_id'].astype(str)) - set(stores['store_id'].astype(str))
print("store_id not in dark_stores:", sorted(missing_stores))

mask_test = no_dup.astype(str).apply(
    lambda c: c.str.contains('test|tst|demo|dummy', case=False, na=False)
).any(axis=1)
print("Test-like rows:", mask_test.sum())
if mask_test.sum() > 0:
    print(no_dup[mask_test].head(3))

for col in ['order_id', 'customer_id']:
    if col in no_dup.columns:
        print(col, "prefixes:", no_dup[col].astype(str).str[:4].value_counts().head(5).to_dict())

if os.path.exists('orders_clean.csv'):
    clean = pd.read_csv('orders_clean.csv')
    print("\nClean rows:", len(clean))
    if 'status' in clean.columns:
        print("Clean status:", clean['status'].value_counts(dropna=False).to_dict())
else:
    print("\norders_clean.csv nahi mili.")

import os
import pandas as pd

print("Files:", os.listdir())

raw_path = "orders_raw.csv"
clean_path = "orders_clean.csv"

if os.path.exists(raw_path):
    raw = pd.read_csv(raw_path)
    no_dup = raw.drop_duplicates()
    print("\n--- RAW DATA ---")
    print("Raw rows:", len(raw))
    print("Exact duplicates:", len(raw) - len(no_dup))
    print("After dedup:", len(no_dup))
    print("Raw columns:", list(no_dup.columns))

    nd = no_dup.copy()
    nd.columns = nd.columns.astype(str).str.strip()

    if "status" in nd.columns:
        print("Raw status (after dedup):", nd["status"].value_counts(dropna=False).to_dict())
    if "city" in nd.columns:
        print("Raw cities (after dedup):", nd["city"].value_counts(dropna=False).to_dict())

    mask_raw = pd.Series(False, index=nd.index)
    if "city" in nd.columns:
        mask_raw = mask_raw | (nd["city"].astype(str).str.strip().str.lower() == "test")
    if "customer_id" in nd.columns:
        mask_raw = mask_raw | (nd["customer_id"].astype(str).str.strip().str.lower() == "test_01")
    if "order_id" in nd.columns:
        mask_raw = mask_raw | (nd["order_id"].astype(str).str.strip().str.upper().str.startswith("QCT"))

    print("Test-like rows in no_dup:", int(mask_raw.sum()))
    if "status" in nd.columns:
        print("Test rows status (no_dup):", nd.loc[mask_raw, "status"].value_counts(dropna=False).to_dict())
    print("Nulls in no_dup:", nd.isna().sum().to_dict())
else:
    print(f"\n'{raw_path}' nahi mili.")

if os.path.exists(clean_path):
    clean = pd.read_csv(clean_path)
    print("\n--- CLEAN DATA ---")
    print("Clean rows:", len(clean))
    print("Clean columns:", list(clean.columns))

    cl = clean.copy()
    cl.columns = cl.columns.astype(str).str.strip()

    if "status" in cl.columns:
        print("Clean status:", cl["status"].value_counts(dropna=False).to_dict())

    city_cols = [c for c in cl.columns if "city" in c.lower()]
    for c in city_cols:
        print(f"Clean '{c}' counts:", cl[c].value_counts(dropna=False).to_dict())

    mask_clean = pd.Series(False, index=cl.index)
    for c in city_cols:
        mask_clean = mask_clean | (cl[c].astype(str).str.strip().str.lower() == "test")
    if "customer_id" in cl.columns:
        mask_clean = mask_clean | (cl["customer_id"].astype(str).str.strip().str.lower() == "test_01")
    if "order_id" in cl.columns:
        mask_clean = mask_clean | (cl["order_id"].astype(str).str.strip().str.upper().str.startswith("QCT"))
        print("Clean order_id prefixes:", cl["order_id"].astype(str).str.strip().str[:3].value_counts().to_dict())

    print("Test rows still in clean:", int(mask_clean.sum()))
    print("Nulls in clean:", cl.isna().sum().to_dict())
else:
    print(f"\n'{clean_path}' nahi mili.")

import pandas as pd

orders = pd.read_csv("orders_clean.csv")
before = len(orders)

mask = pd.Series(True, index=orders.index)

for col in orders.columns:
    col_name = col.strip().lower()
    if col_name in ("city", "city_x", "city_y", "customer_id"):
        mask = mask & (
            ~orders[col]
            .astype(str)
            .str.strip()
            .str.lower()
            .str.contains("test", na=False)
        )
    elif col_name == "order_id":
        mask = mask & (
            ~orders[col]
            .astype(str)
            .str.strip()
            .str.upper()
            .str.startswith("QCT", na=False)
        )

orders = orders[mask]
orders.to_csv("orders_clean.csv", index=False)

print("Before:", before)
print("Removed test rows:", before - len(orders))
print("Updated clean rows:", len(orders))

import sqlite3, pandas as pd
con = sqlite3.connect("qc.db")
pd.read_csv("orders_clean.csv").to_sql("orders_clean", con, if_exists="replace", index=False)
print(pd.read_sql("SELECT COUNT(*) AS n FROM orders_clean", con))

# Top 3 Delay Drivers by Store
query = """
SELECT
    store_id, category,
    strftime('%H', order_ts) AS hour_of_day,
    COUNT(*) AS delayed_orders
FROM orders_clean
WHERE delivery_minutes > 10
GROUP BY store_id, category, hour_of_day
ORDER BY delayed_orders DESC
LIMIT 3
"""

df_delays = pd.read_sql_query(query, con)
print(df_delays)

