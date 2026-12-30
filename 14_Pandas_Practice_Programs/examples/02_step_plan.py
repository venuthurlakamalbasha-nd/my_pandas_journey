"""
Example 02: Step 2: plan in comments

Topic: Pandas Practice Programs

Purpose:
Turn the question into small steps, then code them.
"""

import pandas as pd


df = pd.DataFrame({"fruit": ["fig", "date", "fig"], "money": [40, 90, 70]})

# 1. Group by fruit
# 2. Add up money
# 3. Sort from high to low
totals = df.groupby("fruit")["money"].sum().sort_values(ascending=False)
print(totals)

# Expected Output:
# fruit
# fig     110
# date     90
# Name: money, dtype: int64
