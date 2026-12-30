"""
Program 32: Product share inside each region

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Find each sale as a percentage of its region total.

Logic:
Use transform to repeat the region total on every row.
"""

import pandas as pd

df = pd.DataFrame({"region": ["N", "N", "S"], "sales": [30, 70, 50]})
total = df.groupby("region")["sales"].transform("sum")
df["percent"] = df["sales"] / total * 100
print(df)

# Explanation:
# transform keeps the original number of rows.

# Expected Output:
#   region  sales  percent
# 0      N     30     30.0
# 1      N     70     70.0
# 2      S     50    100.0
