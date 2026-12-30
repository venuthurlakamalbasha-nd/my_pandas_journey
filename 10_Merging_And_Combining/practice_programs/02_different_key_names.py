"""
Program 02: Merge keys with different names

Topic: Merging and Combining Data
Difficulty: Beginner

Problem Statement:
Attach department names when the key columns are named differently.

Logic:
Use left_on and right_on.
"""

import pandas as pd

staff = pd.DataFrame({"name": ["Hema", "Ivan"], "dept_code": [10, 20]})
depts = pd.DataFrame({"code": [10, 20], "dept": ["HR", "IT"]})

result = staff.merge(depts, left_on="dept_code", right_on="code")
print(result.drop(columns="code"))

# Explanation:
# Both key columns remain, so drop the repeated one.

# Expected Output:
#    name  dept_code dept
# 0  Hema         10   HR
# 1  Ivan         20   IT
