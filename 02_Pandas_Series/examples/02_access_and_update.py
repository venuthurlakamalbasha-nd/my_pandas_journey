"""
Example 02: Access, update and operate

Topic: Pandas Series

Purpose:
Read, change and calculate with Series values, and view attributes.
"""

import pandas as pd

prices = pd.Series([100, 250, 80], index=["pen", "bag", "cup"])

# Access by label and by position
print(prices.loc["bag"], prices.iloc[0])

# Update one value
prices.loc["cup"] = 90

# Operations apply to every value
print(prices * 2)
print(prices[prices > 95])

# Attributes describe the Series
print(prices.index.tolist())
print(prices.values)
print(prices.dtype, prices.shape, prices.size)

# Expected Output:
# 250 100
# pen    200
# bag    500
# cup    180
# dtype: int64
# pen    100
# bag    250
# dtype: int64
# ['pen', 'bag', 'cup']
# [100 250  90]
# int64 (3,) 3
