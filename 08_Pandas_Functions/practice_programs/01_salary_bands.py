"""
Program 01: Create salary bands

Topic: Pandas Functions
Difficulty: Beginner

Problem Statement:
Label salaries as Low, Mid or High.

Logic:
Write a function and apply it to each value with map.
"""

import pandas as pd


def band(salary):
    """Return the band name for a salary."""
    if salary < 50000:
        return "Low"
    if salary < 80000:
        return "Mid"
    return "High"


salaries = pd.Series([45000, 67000, 99000])
print(salaries.map(band))

# Explanation:
# map sends every salary to the function and collects the labels.

# Expected Output:
# 0     Low
# 1     Mid
# 2    High
# dtype: str
