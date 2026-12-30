"""
Program 34: Cross-tabulate two categories

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Count pass and fail results by section.

Logic:
Use crosstab.
"""

import pandas as pd

df = pd.DataFrame({"section": ["A", "A", "B"],
                   "result": ["Pass", "Fail", "Pass"]})
print(pd.crosstab(df["section"], df["result"]))

# Explanation:
# Each cell counts one combination.

# Expected Output:
# result   Fail  Pass
# section
# A           1     1
# B           0     1
