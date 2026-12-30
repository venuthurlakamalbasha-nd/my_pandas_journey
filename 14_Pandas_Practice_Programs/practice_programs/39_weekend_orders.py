"""
Program 39: Find weekend orders

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Keep orders placed on Saturday or Sunday.

Logic:
Use dayofweek, where Monday is 0.
"""

import pandas as pd

dates = pd.to_datetime(pd.Series(["2026-05-01", "2026-05-02", "2026-05-03"]))
print(dates[dates.dt.dayofweek >= 5])

# Explanation:
# Values 5 and 6 are the weekend.

# Expected Output:
# 1   2026-05-02
# 2   2026-05-03
# dtype: datetime64[us]
