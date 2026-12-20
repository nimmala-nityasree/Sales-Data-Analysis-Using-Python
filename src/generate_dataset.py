"""
generate_dataset.py
-------------------
Creates the raw CSV files used in this project.

The data is SYNTHETIC but modelled on a realistic Indian consumer-electronics
retailer (prices in INR, Indian cities, festive-season demand, UPI payments...).
A fixed random seed makes the output reproducible: running this script twice
gives identical files.

The raw files are deliberately "messy" (duplicates, missing values, inconsistent
city spellings, different date formats in each file) so that the data-cleaning
step in the notebook has real work to do.

Run:  python src/generate_dataset.py
"""

import numpy as np
import pandas as pd
from pathlib import Path

SEED = 42
rng = np.random.default_rng(SEED)

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(exist_ok=True)

# ------------------------------------------------------------------ products
# product_id, name, category, list price (INR), cost as share of price, popularity weight
PRODUCTS = [
    ("P101", "Dell Inspiron 15 Laptop",        "Laptops",     54990, 0.82, 0.6),
    ("P102", "HP Pavilion 14 Laptop",          "Laptops",     62990, 0.84, 0.5),
    ("P103", "Lenovo IdeaPad Slim 3 Laptop",   "Laptops",     41990, 0.80, 0.8),
    ("P201", "Samsung Galaxy M35 5G",          "Smartphones", 18999, 0.85, 2.0),
    ("P202", "Redmi Note 13 5G",               "Smartphones", 16499, 0.86, 2.5),
    ("P203", "OnePlus Nord CE4",               "Smartphones", 24999, 0.84, 1.2),
    ("P204", "Apple iPhone 15",                "Smartphones", 69900, 0.90, 0.5),
    ("P301", "boAt Airdopes 141 Earbuds",      "Audio",        1299, 0.55, 5.0),
    ("P302", "Sony WH-CH520 Headphones",       "Audio",        4490, 0.70, 1.5),
    ("P303", "JBL Flip 6 Speaker",             "Audio",        9999, 0.72, 1.0),
    ("P401", "Noise ColorFit Pulse Smartwatch", "Wearables",   2999, 0.58, 3.0),
    ("P402", "Fire-Boltt Ninja Call Pro",      "Wearables",    1999, 0.55, 3.0),
    ("P501", "Logitech M331 Silent Mouse",     "Accessories",   899, 0.60, 4.0),
    ("P502", "Anker 20W Fast Charger",         "Accessories",  1299, 0.55, 4.0),
    ("P503", "SanDisk 128GB Pen Drive",        "Accessories",   799, 0.60, 3.5),
    ("P504", "Mi Power Bank 20000mAh",         "Accessories",  2199, 0.62, 3.0),
]
products = pd.DataFrame(PRODUCTS, columns=["product_id", "product_name", "category",
                                           "list_price", "cost_ratio", "weight"])

# -------------------------------------------------------------------- cities
CITIES = ["Mumbai", "Delhi", "Bengaluru", "Chennai", "Hyderabad", "Pune", "Kolkata", "Ahmedabad"]
CITY_W = np.array([17, 16, 18, 13, 12, 9, 8, 7], dtype=float)
CITY_W /= CITY_W.sum()

# Monthly demand multipliers (festive season Oct-Nov, Republic Day / Independence Day sales)
MONTH_MULT = {1: 1.05, 2: 0.85, 3: 0.95, 4: 0.90, 5: 1.00, 6: 0.92,
              7: 1.00, 8: 1.08, 9: 1.00, 10: 1.35, 11: 1.50, 12: 1.15}
BASE_ORDERS_PER_MONTH = 560

PAYMENTS = ["UPI", "Credit Card", "Debit Card", "Cash on Delivery", "Net Banking"]
PAY_W = [0.38, 0.22, 0.17, 0.15, 0.08]

rows = []
order_no = 1
cust_pool = np.arange(1001, 6001)  # 5,000 customers

for month in range(1, 13):
    n = int(BASE_ORDERS_PER_MONTH * MONTH_MULT[month])
    days_in_month = pd.Period(f"2024-{month:02d}").days_in_month
    all_days = pd.date_range(f"2024-{month:02d}-01", periods=days_in_month)
    # Weekends get a little more traffic
    day_w = np.where(all_days.dayofweek >= 5, 1.25, 1.0)
    day_w = day_w / day_w.sum()

    dates = rng.choice(all_days, size=n, p=day_w)
    cities = rng.choice(CITIES, size=n, p=CITY_W)
    pids = rng.choice(products["product_id"], size=n, p=products["weight"] / products["weight"].sum())

    # Bengaluru (tech hub) buys slightly more laptops: re-draw some of its orders as laptops
    laptop_ids = ["P101", "P102", "P103"]
    blr = np.where(cities == "Bengaluru")[0]
    switch = rng.choice(blr, size=int(len(blr) * 0.05), replace=False)
    pids[switch] = rng.choice(laptop_ids, size=len(switch))

    # Discounts are deeper in sale months
    sale_month = month in (1, 8, 10, 11)
    disc_choices = [0, 5, 10, 15, 20] if sale_month else [0, 0, 5, 10]
    discounts = rng.choice(disc_choices, size=n)

    for i in range(n):
        pid = pids[i]
        cat = products.loc[products.product_id == pid, "category"].iat[0]
        if cat in ("Laptops", "Smartphones"):
            qty = rng.choice([1, 2], p=[0.93, 0.07])
        elif cat in ("Audio", "Wearables"):
            qty = rng.choice([1, 2, 3], p=[0.75, 0.20, 0.05])
        else:
            qty = rng.choice([1, 2, 3, 4], p=[0.50, 0.28, 0.15, 0.07])

        list_price = products.loc[products.product_id == pid, "list_price"].iat[0]
        rows.append({
            "order_id": f"ORD{order_no:05d}",
            "order_date": pd.Timestamp(dates[i]),
            "customer_id": int(rng.choice(cust_pool)),
            "city": cities[i],
            "product_id": pid,
            "quantity": int(qty),
            "unit_price": float(list_price),
            "discount_pct": float(discounts[i]),
            "payment_method": rng.choice(PAYMENTS, p=PAY_W),
        })
        order_no += 1

sales = pd.DataFrame(rows).sort_values("order_date").reset_index(drop=True)

# --------------------------------------------------------- inject realistic mess
n_all = len(sales)

# 1) Inconsistent city spellings / whitespace / casing
idx = rng.choice(n_all, size=int(n_all * 0.04), replace=False)
messy_city = {"Bengaluru": ["Bangalore", "bengaluru", "BENGALURU "],
              "Mumbai": ["mumbai", "Mumbai ", "Bombay"],
              "Delhi": ["delhi", "New Delhi", "DELHI"],
              "Chennai": ["chennai ", "CHENNAI", "Madras"],
              "Hyderabad": ["hyderabad", "Hyderabad "],
              "Pune": ["pune", "PUNE"],
              "Kolkata": ["kolkata", "Calcutta"],
              "Ahmedabad": ["ahmedabad", "AHMEDABAD "]}
for i in idx:
    c = sales.at[i, "city"]
    sales.at[i, "city"] = rng.choice(messy_city[c])

# 2) Missing values
sales.loc[rng.choice(n_all, int(n_all * 0.015), replace=False), "city"] = np.nan
sales.loc[rng.choice(n_all, int(n_all * 0.010), replace=False), "quantity"] = np.nan
sales.loc[rng.choice(n_all, int(n_all * 0.020), replace=False), "discount_pct"] = np.nan
sales.loc[rng.choice(n_all, int(n_all * 0.008), replace=False), "payment_method"] = np.nan

# 3) Exact duplicate rows (e.g. a double-submitted export)
dups = sales.sample(n=45, random_state=SEED)
sales = pd.concat([sales, dups], ignore_index=True).sort_values("order_date", kind="stable").reset_index(drop=True)

# ------------------------------------------------ split into two files by half-year
h1 = sales[sales["order_date"] < "2024-07-01"].copy()
h2 = sales[sales["order_date"] >= "2024-07-01"].copy()

# Each system exports dates differently -> another thing to fix when combining
h1["order_date"] = h1["order_date"].dt.strftime("%Y-%m-%d")      # 2024-03-15
h2["order_date"] = h2["order_date"].dt.strftime("%d/%m/%Y")      # 15/09/2024

h1.to_csv(DATA_DIR / "sales_data.csv", index=False)
h2.to_csv(DATA_DIR / "sales_data_h2.csv", index=False)
products[["product_id", "product_name", "category", "cost_ratio", "list_price"]].assign(
    cost_price=lambda d: (d.list_price * d.cost_ratio).round(0)
)[["product_id", "product_name", "category", "cost_price"]].to_csv(DATA_DIR / "products.csv", index=False)

print(f"sales_data.csv     (Jan-Jun): {len(h1):,} rows")
print(f"sales_data_h2.csv  (Jul-Dec): {len(h2):,} rows")
print(f"products.csv                : {len(products)} rows")
