"""
Program 07: Exclude cancelled orders

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Keep orders whose status is not Cancelled or Returned.

Logic:
Negate isin with the ~ operator.
"""

import pandas as pd

df = pd.DataFrame({"order": [1, 2, 3],
                   "status": ["Done", "Cancelled", "Returned"]})
print(df[~df["status"].isin(["Cancelled", "Returned"])])

# Explanation:
# ~ turns True into False and False into True.

# Expected Output:
#    order status
# 0      1   Done
