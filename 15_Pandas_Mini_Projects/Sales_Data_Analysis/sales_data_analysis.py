"""
Mini Project 2: Sales Data Analysis

Purpose:
Clean order data and measure revenue by product, category, region and
month.
"""

from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"

# Step 1: Load the dataset
raw = pd.read_csv(HERE / "sales.csv", parse_dates=["Order_Date"])
print("Shape:", raw.shape)
print("Missing values:")
print(raw.isna().sum())

# Step 2: Remove duplicate records
df = raw.drop_duplicates().copy()
print("Duplicates removed:", len(raw) - len(df))

# Step 3: Recover missing numbers using Sales = Quantity x Price
df["Quantity"] = df["Quantity"].fillna(df["Sales"] / df["Price"])
df["Price"] = df["Price"].fillna(df["Sales"] / df["Quantity"])
df["Sales"] = df["Sales"].fillna(df["Quantity"] * df["Price"])
df["Quantity"] = df["Quantity"].astype(int)

# Step 4: Validate the cleaned data
assert (df["Sales"] == df["Quantity"] * df["Price"]).all()
assert df["Order_ID"].is_unique

# Step 5: Total revenue
total = df["Sales"].sum()
print(f"\nTotal revenue: {total:,.0f}")

# Step 6: Product performance (best-selling by units, top by revenue)
products = df.groupby("Product").agg(
    units=("Quantity", "sum"), revenue=("Sales", "sum"))
products["share_percent"] = (products["revenue"] / total * 100).round(1)
products = products.sort_values("revenue", ascending=False)
print("\nProducts by revenue:")
print(products.to_string())
print("Best-selling by units:", products["units"].idxmax())
print("Top by revenue:", products["revenue"].idxmax())

# Step 7: Category and region analysis
category = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
region = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
print("\nCategory-wise sales:")
print(category)
print("\nRegion-wise revenue:")
print(region)

# Step 8: Monthly analysis
monthly = df.resample("MS", on="Order_Date")["Sales"].sum()
report = pd.DataFrame({
    "revenue": monthly,
    "growth_percent": monthly.pct_change().mul(100).round(1),
})
report.index = report.index.strftime("%Y-%m")
print("\nMonthly sales:")
print(report.to_string())

# Step 9: Export the results
OUTPUT.mkdir(exist_ok=True)
df.to_csv(OUTPUT / "clean_sales.csv", index=False)
products.to_csv(OUTPUT / "product_summary.csv")
report.to_csv(OUTPUT / "monthly_summary.csv")

# Expected Output:
# Shape: (25, 8)
# Missing values:
# Order_ID      0
# Product       0
# Category      0
# Quantity      1
# Price         1
# Sales         1
# Order_Date    0
# Region        0
# dtype: int64
# Duplicates removed: 1
#
# Total revenue: 1,067,500
#
# Products by revenue:
#           units   revenue  share_percent
# Product
# Laptop       12  660000.0           61.8
# Monitor      14  168000.0           15.7
# Chair        23  103500.0            9.7
# Desk          9   63000.0            5.9
# Keyboard     32   48000.0            4.5
# Mouse        50   25000.0            2.3
# Best-selling by units: Mouse
# Top by revenue: Laptop
#
# Category-wise sales:
# Category
# Electronics    828000.0
# Furniture      166500.0
# Accessories     73000.0
# Name: Sales, dtype: float64
#
# Region-wise revenue:
# Region
# South    437500.0
# North    265000.0
# East     189000.0
# West     176000.0
# Name: Sales, dtype: float64
#
# Monthly sales:
#              revenue  growth_percent
# Order_Date
# 2026-01     184000.0             NaN
# 2026-02      96500.0           -47.6
# 2026-03      63500.0           -34.2
# 2026-04     268500.0           322.8
# 2026-05     166000.0           -38.2
# 2026-06     289000.0            74.1
