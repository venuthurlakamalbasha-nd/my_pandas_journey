"""
Program 23: Convert Yes/No to boolean

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Convert answers into True and False.

Logic:
Map each word to a boolean.
"""

import pandas as pd

answers = pd.Series(["Yes", "No", "Yes"])
flags = answers.map({"Yes": True, "No": False})
print(flags.tolist(), flags.sum())

# Explanation:
# A boolean column can be summed and filtered.

# Expected Output:
# [True, False, True] 2
