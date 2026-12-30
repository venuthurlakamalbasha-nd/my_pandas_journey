"""
Program 02: Clean phone numbers

Topic: Data Cleaning
Difficulty: Intermediate

Problem Statement:
Remove symbols from phone numbers and keep only 10-digit values.

Logic:
Delete non-digits with a pattern and test the length.
"""

import pandas as pd

phones = pd.Series(["98765-43210", "(91234) 56789", "12345"])
digits = phones.str.replace(r"\D", "", regex=True)
print(digits[digits.str.len() == 10])

# Explanation:
# The pattern \D means any character that is not a digit.

# Expected Output:
# 0    9876543210
# 1    9123456789
# dtype: str
