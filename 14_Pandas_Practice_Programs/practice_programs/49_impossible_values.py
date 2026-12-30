"""
Program 49: Remove impossible values

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Treat ages outside 0 to 120 as missing.

Logic:
Use where with between.
"""

import pandas as pd

ages = pd.Series([25, -3, 40, 400])
print(ages.where(ages.between(0, 120)))

# Explanation:
# where keeps values that pass and blanks the rest.

# Expected Output:
# 0    25.0
# 1     NaN
# 2    40.0
# 3     NaN
# dtype: float64
