"""
Program 01: Find hot days

Topic: Pandas Series
Difficulty: Beginner

Problem Statement:
From a week of temperatures, show the days above 30 degrees.

Logic:
Label temperatures with days and filter with a condition.
"""

import pandas as pd

temps = pd.Series([29, 32, 31, 28], index=["Mon", "Tue", "Wed", "Thu"])
print(temps[temps > 30])

# Explanation:
# The condition creates True/False values and only True rows are kept.

# Expected Output:
# Tue    32
# Wed    31
# dtype: int64
