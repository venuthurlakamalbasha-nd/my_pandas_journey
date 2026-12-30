"""
Program 26: Day of highest and lowest sales

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Name the best and worst sales days.

Logic:
Use idxmax and idxmin.
"""

import pandas as pd

sales = pd.Series([40, 95, 20], index=["Fri", "Sat", "Sun"])
print("Best:", sales.idxmax(), "Worst:", sales.idxmin())

# Explanation:
# They return labels, not values.

# Expected Output:
# Best: Sat Worst: Sun
