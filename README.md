# 🛒 Sales Data Analysis — Consumer-Electronics Retailer (2024)

> Week 2 internship project · **Codomax Digital Solutions** · Python · Pandas · NumPy · Matplotlib

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/YOUR_USERNAME/Sales-Data-Analysis/blob/main/notebooks/sales_analysis.ipynb)

---

## 📌 Project Overview

This project analyses a full year (2024) of order data from an Indian consumer-electronics retailer selling laptops, smartphones, audio products, wearables and accessories across eight major cities.

The raw data comes in **three CSV files** with realistic quality problems (duplicates, missing values, inconsistent city names and two different date formats). The project cleans and combines them, engineers new columns (Total Sales, Profit, Month …), explores the data, builds ten charts, and turns the results into **business insights and recommendations**.

## 🎯 Objectives

* Clean and combine multiple CSV files into one analysis-ready dataset
* Measure total revenue, profit and other business KPIs
* Identify monthly sales trends and best-performing months
* Find top-selling products and compare product / category performance
* Compare sales performance across cities
* Evaluate whether discounts help or hurt profitability
* Deliver actionable recommendations based on the actual results

## 🛠️ Technologies Used

| Tool | Purpose |
|---|---|
| Python 3 | Core language |
| Pandas | Loading, cleaning, merging, grouping, pivoting |
| NumPy | Conditional columns (`where`, `select`), array maths |
| Matplotlib | All visualisations |
| Google Colab / Jupyter | Running the notebook |

## 📂 Repository Structure

```
Sales-Data-Analysis/
├── data/
│   ├── sales_data.csv          # Raw orders, Jan–Jun 2024
│   ├── sales_data_h2.csv       # Raw orders, Jul–Dec 2024
│   ├── products.csv            # Product master (name, category, cost price)
│   └── sales_cleaned.csv       # Output of the cleaning step
├── notebooks/
│   └── sales_analysis.ipynb    # Full analysis (cleaning → EDA → charts → insights)
├── src/
│   └── generate_dataset.py     # Script that created the raw data (reproducible, seed = 42)
├── visualizations/             # 10 charts saved by the notebook
├── README.md
└── requirements.txt
```

## 📊 Dataset Description

The data is **synthetic but modelled on real retail behaviour** (Indian cities, ₹ prices, festive-season demand, UPI-heavy payments). It was generated with `src/generate_dataset.py` using a fixed random seed, so it is fully reproducible. Raw data = 7,184 rows; clean data = 7,068 orders.

**Sales files** (`sales_data.csv`, `sales_data_h2.csv`) — one row per order

| Column | Description |
|---|---|
| `order_id` | Unique order number |
| `order_date` | Order date (H1 file: `YYYY-MM-DD`, H2 file: `DD/MM/YYYY`) |
| `customer_id` | Customer identifier |
| `city` | Delivery city |
| `product_id` | Product code (links to `products.csv`) |
| `quantity` | Units purchased |
| `unit_price` | List price per unit (₹) |
| `discount_pct` | Discount given (%) |
| `payment_method` | UPI, Credit Card, Debit Card, Cash on Delivery, Net Banking |

**Product master** (`products.csv`): `product_id`, `product_name`, `category`, `cost_price`

**Columns created during analysis:** `gross_sales`, `discount_amount`, `total_sales`, `total_cost`, `profit`, `month_num`, `month`, `quarter`, `weekday`, `is_weekend`, `order_size`.

## 🧹 Data Cleaning Process

| Step | Problem found | Action | Result |
|---|---|---|---|
| 1 | Two different date formats | Parsed each file with its own explicit `format=` and combined with `pd.concat` | One datetime column, 1 Jan – 31 Dec 2024 |
| 2 | Duplicate rows | `drop_duplicates()` | 45 removed |
| 3 | 28 spellings of 8 cities (`BENGALURU `, `Bangalore`, `Madras` …) | `str.strip()`, `str.title()` and a mapping dictionary | 8 clean city names |
| 4 | Missing `quantity` | Dropped the rows (cannot calculate revenue without it) | 71 rows removed |
| 5 | Missing `discount_pct` | Filled with 0 (assumed no discount) | 142 values |
| 6 | Missing `city` / `payment_method` | Filled with `"Unknown"` | 107 / 57 values |
| 7 | `quantity` stored as float | Converted to `int`; text columns to `category` | Correct dtypes |
| 8 | Product details in another file | `merge()` on `product_id` with `validate="many_to_one"` | 0 unmatched orders |
| 9 | Quality gate | `assert` checks (unique IDs, no nulls, positive sales) | All passed |

## 🔍 Analysis Performed

* **KPIs:** revenue, profit, margin, orders, units, customers, average order value
* **Time analysis:** monthly and quarterly revenue, month-over-month growth, best / worst months
* **Product analysis:** revenue, units, profit and margin per product and per category; Pareto (80/20) analysis
* **City analysis:** revenue, orders, average order value, and category mix per city
* **Discount analysis:** margin by discount level, loss-making orders
* **Other metrics:** repeat-customer rate, payment-method mix, weekday vs weekend revenue, order-size mix

### Headline results

| Metric | Value |
|---|---|
| Total revenue | ₹6.39 Cr |
| Total profit | ₹1.03 Cr (16.0% margin) |
| Orders / units sold | 7,068 / 10,279 |
| Unique customers | 3,783 |
| Average order value | ₹9,046 |
| Best month | October — ₹72.13 L |
| Weakest month | April — ₹39.79 L |
| Top product by revenue | Apple iPhone 15 — ₹75.95 L |
| Top product by units | Logitech M331 Silent Mouse — 1,407 units |
| Top city | Bengaluru — 19.8% of revenue |

## 📈 Key Visualizations

**Monthly revenue trend**
![Monthly revenue trend](visualizations/01_monthly_revenue_trend.png)

**Top 10 products by revenue**
![Top products by revenue](visualizations/02_top_products_by_revenue.png)

**Top 10 products by units sold**
![Top products by units](visualizations/03_top_products_by_units.png)

**Revenue by city**
![Revenue by city](visualizations/04_sales_by_city.png)

**Product performance: revenue vs profit**
![Revenue vs profit](visualizations/05_product_revenue_vs_profit.png)

**Category mix: revenue share vs units share**
![Category mix](visualizations/06_category_revenue_vs_units.png)

**Monthly revenue by category**
![Monthly revenue by category](visualizations/07_monthly_revenue_by_category.png)

**What each city buys**
![City category heatmap](visualizations/08_city_category_heatmap.png)

**Discount level vs profit margin**
![Discount vs margin](visualizations/09_discount_vs_margin.png)

**Pareto analysis**
![Pareto chart](visualizations/10_pareto_product_revenue.png)

## 💡 Business Insights

1. **Revenue is festive-driven, but profit is not.** Oct + Nov brought 22.5% of annual revenue, but sale months run at ~12% margin vs 17–20% in other months. October's profit (₹8.86 L) was lower than June's (₹9.19 L) despite 42% higher revenue.
2. **Phones and laptops bring revenue; small items bring profit.** Smartphones + Laptops are 76.0% of revenue but 16.0% of units. Accessories + Audio + Wearables are 24.0% of revenue but **51.4% of profit**.
3. **The #1 revenue product has the thinnest margin.** iPhone 15 leads revenue (₹75.95 L) but earns a 4.7% margin (3.5% of total profit); boAt Airdopes earn 41.4%.
4. **Sales are concentrated by city.** Bengaluru, Mumbai and Delhi make up 50.5% of revenue. Laptops are 44.5% of Bengaluru's revenue vs 30.2% in other cities.
5. **Deep discounts destroy margin without increasing basket size.** Margin drops from 20.8% (no discount) to 3.3% (20% discount), while units per order stay flat (1.45 vs 1.42). 130 orders were sold at a loss, and total discounts equal ~39% of total profit.
6. **Weekends outperform weekdays** by 28% in average daily revenue (₹2.07 L vs ₹1.62 L).
7. **45.1% of customers bought only once**, which signals a retention opportunity.
8. **Orders above ₹30,000 are just 8.0% of orders but 48.3% of revenue.**

### Recommendations

* Judge festive campaigns on **profit**, not revenue; plan inventory for Oct–Nov from September.
* **Cap smartphone discounts at 10%**; use bundles, UPI cashback or free accessories instead.
* **Bundle accessories** with phone and laptop orders to raise profit per order.
* Focus laptop stock and promotions on Bengaluru; test growth campaigns in Kolkata and Ahmedabad.
* Schedule campaigns and delivery capacity around weekends.
* Launch a loyalty / follow-up programme to convert one-time buyers.
* Use Feb–May (the slow period) for bundle offers to lift sales.

## ▶️ How to Run the Project

### Option A — Google Colab (easiest)

1. Push this repository to GitHub, then click the **Open in Colab** badge above (replace `YOUR_USERNAME` in the badge link first).
2. **Run → Run all.** If Colab can't find the `data/` folder, the notebook will prompt you to upload the three CSV files (`sales_data.csv`, `sales_data_h2.csv`, `products.csv`).
3. Charts are saved to `visualizations/` inside the Colab session — download them from the Files panel.

*Alternative:* in a Colab cell run
`!git clone https://github.com/YOUR_USERNAME/Sales-Data-Analysis.git` then `%cd Sales-Data-Analysis/notebooks`, and open the notebook from there.

### Option B — Run locally

```bash
git clone https://github.com/YOUR_USERNAME/Sales-Data-Analysis.git
cd Sales-Data-Analysis
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook notebooks/sales_analysis.ipynb
```

### (Optional) Regenerate the raw data

```bash
python src/generate_dataset.py
```

## ✅ Conclusion

The project shows the full analyst workflow: messy multi-file data → clean dataset → KPIs → visual story → recommendations. The main message is that **revenue and profit tell different stories**. Phones and festive sales bring the headline revenue, while accessories, disciplined discounting and customer retention protect the profit. The biggest practical win for this retailer would be to cap deep discounts and bundle high-margin accessories with high-ticket items.

**Limitations:** the data is synthetic and covers one year, so the insights illustrate the method rather than describe a real company; discount-versus-volume results are descriptive and would need an A/B test to prove causation.

---
*Author: Your Name · Codomax Digital Solutions Internship · Week 2*
