"""
Program 37: Stack files and keep the source

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Combine two branch tables and remember the branch.

Logic:
Pass keys to concat and reset the index.
"""

import pandas as pd

pune = pd.DataFrame({"sales": [10, 20]})
agra = pd.DataFrame({"sales": [30]})
both = pd.concat([pune, agra], keys=["Pune", "Agra"], names=["branch", "n"])
print(both.reset_index(level="branch").reset_index(drop=True))

# Explanation:
# The keys become an index level that we turn into a column.

# Expected Output:
#   branch  sales
# 0   Pune     10
# 1   Pune     20
# 2   Agra     30
