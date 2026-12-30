"""
Program 21: Convert currency text

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Turn values such as Rs 1,200 into numbers.

Logic:
Remove the text and commas, then convert.
"""

import pandas as pd

prices = pd.Series(["Rs 1,200", "Rs 950"])
cleaned = prices.str.replace("Rs ", "", regex=False)
cleaned = cleaned.str.replace(",", "", regex=False).astype(int)
print(cleaned)

# Explanation:
# Clean the characters before calling astype.

# Expected Output:
# 0    1200
# 1     950
# dtype: int64
