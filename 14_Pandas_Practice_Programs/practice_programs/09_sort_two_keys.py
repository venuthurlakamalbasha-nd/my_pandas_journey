"""
Program 09: Sort by two columns

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Sort by class ascending and marks descending.

Logic:
Pass lists to sort_values.
"""

import pandas as pd

df = pd.DataFrame({"cls": ["B", "A", "A"], "marks": [90, 70, 85]})
print(df.sort_values(["cls", "marks"], ascending=[True, False]))

# Explanation:
# Each entry in ascending matches one column.

# Expected Output:
#   cls  marks
# 2   A     85
# 1   A     70
# 0   B     90
