"""
Program 02: Add a Pass or Fail column

Topic: Pandas DataFrame
Difficulty: Intermediate

Problem Statement:
Label each student using a pass mark of 40.

Logic:
Start with Fail, then use loc to set Pass where marks are 40 or more.
"""

import pandas as pd

df = pd.DataFrame({"Name": ["Ira", "Om", "Zoya"], "Marks": [72, 33, 40]})
df["Result"] = "Fail"
df.loc[df["Marks"] >= 40, "Result"] = "Pass"
print(df)

# Explanation:
# loc with a condition updates only matching rows.

# Expected Output:
#    Name  Marks Result
# 0   Ira     72   Pass
# 1    Om     33   Fail
# 2  Zoya     40   Pass
