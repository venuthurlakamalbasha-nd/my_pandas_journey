"""
Program 29: Group ages into bands

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Label ages as Child, Adult or Senior.

Logic:
Use cut with bin edges and labels.
"""

import pandas as pd

ages = pd.Series([8, 35, 70])
print(pd.cut(ages, bins=[0, 17, 59, 120],
             labels=["Child", "Adult", "Senior"]))

# Explanation:
# Each bin includes its right edge.

# Expected Output:
# 0     Child
# 1     Adult
# 2    Senior
# dtype: category
# Categories (3, str): ['Child' < 'Adult' < 'Senior']
