"""
Program 40: Calculate due dates

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Add 30 days to each invoice date.

Logic:
Add a Timedelta.
"""

import pandas as pd

issued = pd.to_datetime(pd.Series(["2026-01-15", "2026-02-10"]))
print(issued + pd.Timedelta(days=30))

# Explanation:
# Month boundaries are handled automatically.

# Expected Output:
# 0   2026-02-14
# 1   2026-03-12
# dtype: datetime64[us]
