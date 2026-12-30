"""
Program 17: Remove duplicate emails

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Keep the latest record for each email.

Logic:
Use subset and keep='last'.
"""

import pandas as pd

df = pd.DataFrame({"email": ["a@x.in", "b@x.in", "a@x.in"],
                   "plan": ["free", "pro", "pro"]})
print(df.drop_duplicates(subset="email", keep="last"))

# Explanation:
# Only the email column decides what is a duplicate.

# Expected Output:
#     email plan
# 1  b@x.in  pro
# 2  a@x.in  pro
