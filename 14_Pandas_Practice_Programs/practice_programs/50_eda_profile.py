"""
Program 50: One-table data profile

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Profile a small dataset in one table.

Logic:
Use describe with include='all' and transpose it.
"""

import pandas as pd

df = pd.DataFrame({"pet": ["cat", "dog", "cat"], "weight": [4, 20, 5]})
print(df.describe(include="all").T[["count", "top", "mean", "max"]])

# Explanation:
# Transposing puts one column on each row.

# Expected Output:
#        count  top      mean   max
# pet        3  cat       NaN   NaN
# weight   3.0  NaN  9.666667  20.0
