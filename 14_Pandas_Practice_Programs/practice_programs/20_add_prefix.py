"""
Program 20: Add a column prefix

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Mark all columns as belonging to 2026.

Logic:
Use add_prefix.
"""

import pandas as pd

df = pd.DataFrame({"sales": [5], "cost": [3]})
print(df.add_prefix("y2026_"))

# Explanation:
# It renames every column at once.

# Expected Output:
#    y2026_sales  y2026_cost
# 0            5           3
