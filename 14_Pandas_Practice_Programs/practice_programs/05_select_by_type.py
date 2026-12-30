"""
Program 05: Select columns by name pattern

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Select every column whose name starts with score_.

Logic:
Use filter with a regular expression.
"""

import pandas as pd

df = pd.DataFrame({"id": [1], "score_math": [70], "score_art": [88]})
print(df.filter(regex="^score_"))

# Explanation:
# The ^ symbol means the start of the name.

# Expected Output:
#    score_math  score_art
# 0          70         88
