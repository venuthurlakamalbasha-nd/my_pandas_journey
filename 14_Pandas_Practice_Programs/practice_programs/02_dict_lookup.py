"""
Program 02: Look up a capital

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Find the capital of a country from a Series.

Logic:
Use the country name as the index label.
"""

import pandas as pd

capitals = pd.Series({"India": "New Delhi", "Japan": "Tokyo"})
print(capitals["Japan"])
print("India" in capitals.index)

# Explanation:
# A labeled Series works like a dictionary.

# Expected Output:
# Tokyo
# True
