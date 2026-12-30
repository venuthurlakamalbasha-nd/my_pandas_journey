"""
Program 06: Select the last two rows

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Show the two most recent log entries.

Logic:
Use a negative position slice with iloc.
"""

import pandas as pd

log = pd.DataFrame({"event": ["start", "load", "save", "stop"]})
print(log.iloc[-2:])

# Explanation:
# -2: means from the second last row to the end.

# Expected Output:
#   event
# 2  save
# 3  stop
