"""
Program 14: Forward fill readings

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Fill sensor gaps with the previous reading.

Logic:
Use ffill on the ordered data.
"""

import pandas as pd

readings = pd.Series([21.0, None, None, 23.5])
print(readings.ffill())

# Explanation:
# This suits values that change slowly over time.

# Expected Output:
# 0    21.0
# 1    21.0
# 2    21.0
# 3    23.5
# dtype: float64
