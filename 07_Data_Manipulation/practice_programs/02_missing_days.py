"""
Program 02: Fill missing dates

Topic: Data Manipulation
Difficulty: Intermediate

Problem Statement:
Show zero sales for days that have no record.

Logic:
Create a full date range and reindex the sales on it.
"""

import pandas as pd

sales = pd.Series([5, 8], index=pd.to_datetime(["2026-03-01",
                                                "2026-03-04"]))
all_days = pd.date_range("2026-03-01", "2026-03-04")
print(sales.reindex(all_days, fill_value=0))

# Explanation:
# reindex adds the missing labels and fill_value supplies zero.

# Expected Output:
# 2026-03-01    5
# 2026-03-02    0
# 2026-03-03    0
# 2026-03-04    8
# Freq: D, dtype: int64
