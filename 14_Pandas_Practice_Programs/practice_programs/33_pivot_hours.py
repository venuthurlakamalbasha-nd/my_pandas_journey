"""
Program 33: Pivot hours by person and day

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Turn a long timesheet into a grid.

Logic:
Use pivot_table with sum.
"""

import pandas as pd

df = pd.DataFrame({"who": ["Ann", "Ann", "Raj"],
                   "day": ["Mon", "Tue", "Mon"], "hours": [8, 6, 7]})
print(df.pivot_table(index="who", columns="day", values="hours",
                     aggfunc="sum", fill_value=0))

# Explanation:
# Missing combinations are filled with zero.

# Expected Output:
# day  Mon  Tue
# who
# Ann    8    6
# Raj    7    0
