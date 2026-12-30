"""
Program 01: Compare mean and median

Topic: Exploratory Data Analysis
Difficulty: Beginner

Problem Statement:
Check whether a few large bills pull the average upward.

Logic:
Calculate both measures and compare them.
"""

import pandas as pd

bills = pd.Series([200, 220, 250, 260, 3000])
print("Mean:", bills.mean())
print("Median:", bills.median())

# Explanation:
# A mean far above the median suggests a right-skewed column.

# Expected Output:
# Mean: 786.0
# Median: 250.0
