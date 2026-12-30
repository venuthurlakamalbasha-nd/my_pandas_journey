"""
Program 02: Take a Series out of a DataFrame

Topic: Pandas Introduction
Difficulty: Beginner

Problem Statement:
Extract one column from a table and confirm its type.

Logic:
Select the column with square brackets and print its type name.
"""

import pandas as pd

cities = pd.DataFrame({"City": ["Pune", "Delhi"], "Temp": [28, 34]})

# Selecting one column returns a Series
temperature = cities["Temp"]
print(type(temperature).__name__)
print(temperature)

# Explanation:
# A single column of a DataFrame is returned as a Series.

# Expected Output:
# Series
# 0    28
# 1    34
# Name: Temp, dtype: int64
