"""
Example 03: Find patterns and prepare chart data

Topic: Exploratory Data Analysis

Purpose:
Build summary tables that are ready for plotting.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path, parse_dates=["Order_Date"]).drop_duplicates()
df["Sales"] = df["Sales"].fillna(df["Quantity"] * df["Price"])
df["Month"] = df["Order_Date"].dt.strftime("%Y-%m")

# One row per month and one column per category
table = df.pivot_table(index="Month", columns="Category", values="Sales",
                       aggfunc="sum", fill_value=0)
print(table)

# Expected Output:
# Category  Accessories  Electronics  Furniture
# Month
# 2026-01        5000.0     158000.0    21000.0
# 2026-02       14500.0      55000.0    27000.0
# 2026-03        7500.0      24000.0    32000.0
# 2026-04        7500.0     225000.0    36000.0
# 2026-05       28000.0     110000.0    28000.0
# 2026-06       10500.0     256000.0    22500.0
