"""
Program 01: Series of squares

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Create a Series holding the squares of 1 to 5.

Logic:
Build the numbers with range and raise the Series to power 2.
"""

import pandas as pd

numbers = pd.Series(range(1, 6))
# ** 2 squares each value
print(numbers ** 2)

# Explanation:
# The power operator is applied to every element.

# Expected Output:
# 0     1
# 1     4
# 2     9
# 3    16
# 4    25
# dtype: int64
