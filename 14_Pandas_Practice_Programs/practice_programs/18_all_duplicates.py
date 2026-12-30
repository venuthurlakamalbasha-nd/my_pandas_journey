"""
Program 18: Show every duplicated record

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Display all copies of repeated invoice numbers.

Logic:
Use duplicated with keep=False.
"""

import pandas as pd

df = pd.DataFrame({"invoice": [7, 8, 7], "amount": [100, 50, 120]})
print(df[df.duplicated("invoice", keep=False)])

# Explanation:
# keep=False marks every member of a repeated set.

# Expected Output:
#    invoice  amount
# 0        7     100
# 2        7     120
