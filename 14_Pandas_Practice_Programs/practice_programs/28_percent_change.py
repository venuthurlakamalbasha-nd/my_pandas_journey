"""
Program 28: Monthly growth rate

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Find the percentage change in users each month.

Logic:
Use pct_change and multiply by 100.
"""

import pandas as pd

users = pd.Series([200, 250, 225], index=["Jan", "Feb", "Mar"])
print(users.pct_change().mul(100).round(1))

# Explanation:
# The first month has nothing to compare with.

# Expected Output:
# Jan     NaN
# Feb    25.0
# Mar   -10.0
# dtype: float64
