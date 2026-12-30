"""
Example 03: Series methods

Topic: Pandas Series

Purpose:
Inspect repeated values using common Series methods.
"""

import pandas as pd

cities = pd.Series(["Pune", "Delhi", "Pune", "Goa", "Pune", "Delhi"])

print(cities.head(2))
print(cities.tail(2))
print(cities.unique().tolist())
print("Distinct cities:", cities.nunique())
print(cities.value_counts())
print(cities.describe())
# info() prints its own report, so do not wrap it in print()
cities.info(memory_usage=False)

# Expected Output:
# 0     Pune
# 1    Delhi
# dtype: str
# 4     Pune
# 5    Delhi
# dtype: str
# ['Pune', 'Delhi', 'Goa']
# Distinct cities: 3
# Pune     3
# Delhi    2
# Goa      1
# Name: count, dtype: int64
# count        6
# unique       3
# top       Pune
# freq         3
# dtype: object
# <class 'pandas.Series'>
# RangeIndex: 6 entries, 0 to 5
# Series name: None
# Non-Null Count  Dtype
# --------------  -----
# 6 non-null      str
# dtypes: str(1)
