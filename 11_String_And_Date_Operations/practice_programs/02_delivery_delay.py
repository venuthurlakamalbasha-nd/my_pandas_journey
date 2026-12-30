"""
Program 02: Find late deliveries

Topic: String and Date Operations
Difficulty: Intermediate

Problem Statement:
Find orders that took more than 5 days to deliver.

Logic:
Subtract the order date from the delivery date and filter.
"""

import pandas as pd

df = pd.DataFrame({"order": [1, 2],
                   "ordered": pd.to_datetime(["2026-04-01", "2026-04-02"]),
                   "delivered": pd.to_datetime(["2026-04-04", "2026-04-11"])})
df["days"] = (df["delivered"] - df["ordered"]).dt.days
print(df.loc[df["days"] > 5, ["order", "days"]])

# Explanation:
# Date subtraction gives a time difference, and .dt.days reads it.

# Expected Output:
#    order  days
# 1      2     9
