"""
Program 24: Weighted average grade

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Calculate a grade where subjects have different credits.

Logic:
Sum grade times credit and divide by total credits.
"""

import pandas as pd

df = pd.DataFrame({"grade": [9, 7, 8], "credit": [4, 2, 3]})
result = (df["grade"] * df["credit"]).sum() / df["credit"].sum()
print(round(result, 2))

# Explanation:
# Subjects with more credits count for more.

# Expected Output:
# 8.22
