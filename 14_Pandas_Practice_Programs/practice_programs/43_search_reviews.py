"""
Program 43: Search product reviews

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Count reviews that mention battery in any letter case.

Logic:
Use contains with case=False and na=False.
"""

import pandas as pd

reviews = pd.Series(["Great Battery", "Nice screen", None, "battery weak"])
print(reviews.str.contains("battery", case=False, na=False).sum())

# Explanation:
# Missing reviews are treated as not matching.

# Expected Output:
# 2
