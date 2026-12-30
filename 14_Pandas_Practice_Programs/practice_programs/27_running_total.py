"""
Program 27: Running total of savings

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Show the balance after each deposit.

Logic:
Use cumsum.
"""

import pandas as pd

deposits = pd.Series([500, 200, 300])
print(deposits.cumsum())

# Explanation:
# Each value adds all earlier values.

# Expected Output:
# 0     500
# 1     700
# 2    1000
# dtype: int64
