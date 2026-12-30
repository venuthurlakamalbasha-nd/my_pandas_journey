"""
Example 03: Date filtering, differences and resampling

Topic: String and Date Operations

Purpose:
Filter by date, count days and total sales by month.
"""

import pandas as pd

df = pd.DataFrame({
    "date": pd.to_datetime(["2026-02-10", "2026-01-05", "2026-01-25"]),
    "sales": [300, 100, 200],
}).sort_values("date")

print(df[df["date"].between("2026-01-10", "2026-02-28")])

# Fixed reference date keeps the output the same on every run
df["days_old"] = (pd.Timestamp("2026-03-01") - df["date"]).dt.days
print(df)

# MS means "month start"
print(df.resample("MS", on="date")["sales"].sum())

# Expected Output:
#         date  sales
# 2 2026-01-25    200
# 0 2026-02-10    300
#         date  sales  days_old
# 1 2026-01-05    100        55
# 2 2026-01-25    200        35
# 0 2026-02-10    300        19
# date
# 2026-01-01    300
# 2026-02-01    300
# Freq: MS, Name: sales, dtype: int64
