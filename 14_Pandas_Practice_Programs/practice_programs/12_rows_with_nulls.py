"""
Program 12: Show incomplete rows

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Display rows that have at least one missing value.

Logic:
Apply any across columns.
"""

import pandas as pd

df = pd.DataFrame({"name": ["Uma", "Vik"], "phone": [None, "555"]})
print(df[df.isna().any(axis=1)])

# Explanation:
# axis=1 checks each row.

# Expected Output:
#   name phone
# 0  Uma   NaN
