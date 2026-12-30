"""
Program 11: Count all missing cells

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Count missing cells in the whole table.

Logic:
Sum isna twice: by column, then overall.
"""

import pandas as pd

df = pd.DataFrame({"a": [1, None, 3], "b": [None, None, "x"]})
print("Missing cells:", df.isna().sum().sum())

# Explanation:
# True counts as 1 when summed.

# Expected Output:
# Missing cells: 3
