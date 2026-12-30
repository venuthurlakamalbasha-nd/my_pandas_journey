"""
Program 45: Write CSV to a string

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
See the exact CSV text that Pandas writes.

Logic:
Call to_csv without a path.
"""

import pandas as pd

df = pd.DataFrame({"a": [1, 2], "b": ["x", "y"]})
print(df.to_csv(index=False, lineterminator="\n"))

# Explanation:
# This is handy for checking output before saving.

# Expected Output:
# a,b
# 1,x
# 2,y
