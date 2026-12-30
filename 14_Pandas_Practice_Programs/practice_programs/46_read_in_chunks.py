"""
Program 46: Total a file in chunks

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Sum a column without loading all rows at once.

Logic:
Read with chunksize and add partial sums.
"""

from io import StringIO

import pandas as pd

text = StringIO("amount\n10\n20\n30\n40\n50")
total = 0
for chunk in pd.read_csv(text, chunksize=2):
    total += chunk["amount"].sum()
print(total)

# Explanation:
# Chunks help when a file is very large.

# Expected Output:
# 150
