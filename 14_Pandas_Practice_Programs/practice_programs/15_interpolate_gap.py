"""
Program 15: Estimate a gap

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Estimate missing values between two readings.

Logic:
Use linear interpolation.
"""

import pandas as pd

levels = pd.Series([10.0, None, None, 40.0])
print(levels.interpolate())

# Explanation:
# The gap is divided into equal steps.

# Expected Output:
# 0    10.0
# 1    20.0
# 2    30.0
# 3    40.0
# dtype: float64
