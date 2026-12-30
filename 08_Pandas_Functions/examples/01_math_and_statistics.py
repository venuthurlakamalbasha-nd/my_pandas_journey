"""
Example 01: Math and statistics methods

Topic: Pandas Functions

Purpose:
Use sum, mean, median, mode, min, max, count, std, var, describe, round and
abs.
"""

import pandas as pd

profit = pd.Series([120, -40, 200, 120, None], name="Profit")

print("sum:", profit.sum())
print("mean:", profit.mean())
print("median:", profit.median())
print("mode:", profit.mode().tolist())
print("min/max:", profit.min(), profit.max())
# count ignores the missing value
print("count:", profit.count())
# std and var use the sample formula (ddof=1)
print("std:", round(profit.std(), 2))
print("var:", round(profit.var(), 2))
print(profit.describe().round(2))
print((profit / 3).round(1).tolist())
print(profit.abs().tolist())

# Expected Output:
# sum: 400.0
# mean: 100.0
# median: 120.0
# mode: [120.0]
# min/max: -40.0 200.0
# count: 4
# std: 100.66
# var: 10133.33
# count      4.00
# mean     100.00
# std      100.66
# min      -40.00
# 25%       80.00
# 50%      120.00
# 75%      140.00
# max      200.00
# Name: Profit, dtype: float64
# [40.0, -13.3, 66.7, 40.0, nan]
# [120.0, 40.0, 200.0, 120.0, nan]
