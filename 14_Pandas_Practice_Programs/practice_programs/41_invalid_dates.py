"""
Program 41: Catch invalid dates

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Identify text that is not a real date.

Logic:
Convert with errors='coerce' and check for NaT.
"""

import pandas as pd

text = pd.Series(["2026-04-30", "2026-02-30", "soon"])
dates = pd.to_datetime(text, format="%Y-%m-%d", errors="coerce")
print(text[dates.isna()].tolist())

# Explanation:
# NaT is the missing value for dates.

# Expected Output:
# ['2026-02-30', 'soon']
