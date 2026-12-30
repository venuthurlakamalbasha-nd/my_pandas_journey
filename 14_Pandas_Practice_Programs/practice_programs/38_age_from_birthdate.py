"""
Program 38: Calculate age

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Find completed years of age on 1 January 2026.

Logic:
Subtract birth year and correct for later birthdays.
"""

import pandas as pd

born = pd.to_datetime(pd.Series(["2000-01-01", "1995-08-20"]))
today = pd.Timestamp("2026-01-01")
later = (born.dt.month > today.month) | (
    (born.dt.month == today.month) & (born.dt.day > today.day))
print((today.year - born.dt.year - later).tolist())

# Explanation:
# Comparing month and day avoids leap-year errors.

# Expected Output:
# [26, 30]
