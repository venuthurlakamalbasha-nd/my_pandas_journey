"""
Program 30: Share of votes

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Find each candidate's percentage of votes.

Logic:
Use value_counts with normalize=True.
"""

import pandas as pd

votes = pd.Series(["Red", "Blue", "Red", "Red"])
print(votes.value_counts(normalize=True) * 100)

# Explanation:
# normalize returns proportions.

# Expected Output:
# Red     75.0
# Blue    25.0
# Name: proportion, dtype: float64
