"""
Program 13: Drop mostly empty columns

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Remove columns where over half the values are missing.

Logic:
Find the missing share and keep columns at or below 0.5.
"""

import pandas as pd

df = pd.DataFrame({"id": [1, 2, 3], "fax": [None, None, "9"],
                   "city": ["Ooty", None, "Puri"]})
print(df.loc[:, df.isna().mean() <= 0.5])

# Explanation:
# The mean of True/False values is a proportion.

# Expected Output:
#    id  city
# 0   1  Ooty
# 1   2   NaN
# 2   3  Puri
