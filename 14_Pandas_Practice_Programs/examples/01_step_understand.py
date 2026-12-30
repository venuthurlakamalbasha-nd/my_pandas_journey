"""
Example 01: Step 1: understand the data

Topic: Pandas Practice Programs

Purpose:
Look at the data before writing any solution.
"""

import pandas as pd


# Question: which fruit earned the most money?
df = pd.DataFrame({"fruit": ["fig", "date", "fig"], "money": [40, 90, 70]})
print(df.head())
print(df.dtypes)

# Expected Output:
#   fruit  money
# 0   fig     40
# 1  date     90
# 2   fig     70
# fruit      str
# money    int64
# dtype: object
