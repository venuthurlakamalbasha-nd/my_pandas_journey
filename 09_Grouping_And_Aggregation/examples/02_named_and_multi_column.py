"""
Example 02: Product, month and region summaries

Topic: Grouping and Aggregation

Purpose:
Use named aggregation, several grouping columns and monthly revenue.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path, parse_dates=["Order_Date"]).drop_duplicates()
df["Sales"] = df["Sales"].fillna(df["Quantity"] * df["Price"])

# Product-wise sales with clear column names
products = df.groupby("Product").agg(
    orders=("Order_ID", "count"),
    revenue=("Sales", "sum"),
)
print(products)

# Monthly revenue
month = df["Order_Date"].dt.to_period("M")
print(df.groupby(month)["Sales"].sum())

# Two keys, then turn the keys back into columns
result = df.groupby(["Region", "Category"])["Sales"].sum().reset_index()
print(result.head(6))

# Expected Output:
#           orders   revenue
# Product
# Chair          4  103500.0
# Desk           3   63000.0
# Keyboard       4   48000.0
# Laptop         5  660000.0
# Monitor        4  168000.0
# Mouse          4   25000.0
# Order_Date
# 2026-01    184000.0
# 2026-02     96500.0
# 2026-03     63500.0
# 2026-04    268500.0
# 2026-05    166000.0
# 2026-06    289000.0
# Freq: M, Name: Sales, dtype: float64
#   Region     Category     Sales
# 0   East  Accessories   13000.0
# 1   East  Electronics  158000.0
# 2   East    Furniture   18000.0
# 3  North  Accessories   23000.0
# 4  North  Electronics  201000.0
# 5  North    Furniture   41000.0
