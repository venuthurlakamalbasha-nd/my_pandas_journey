"""
Example 03: agg(), transform() and groupby()

Topic: Pandas Functions

Purpose:
Compare reducing values with keeping the original shape.
"""

import pandas as pd

df = pd.DataFrame({"Team": ["X", "X", "Y"], "Points": [10, 20, 40]})

# agg returns summaries
print(df["Points"].agg(["min", "max", "mean"]).round(2))

# groupby returns one result per group
print(df.groupby("Team")["Points"].sum())

# transform returns one result per original row
df["TeamTotal"] = df.groupby("Team")["Points"].transform("sum")
df["Share"] = (df["Points"] / df["TeamTotal"]).round(2)
print(df)

# Expected Output:
# min     10.00
# max     40.00
# mean    23.33
# Name: Points, dtype: float64
# Team
# X    30
# Y    40
# Name: Points, dtype: int64
#   Team  Points  TeamTotal  Share
# 0    X      10         30   0.33
# 1    X      20         30   0.67
# 2    Y      40         40   1.00
