"""
Program 16: Fill a category with the mode

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Fill missing sizes with the most common size.

Logic:
Take the first value returned by mode.
"""

import pandas as pd

sizes = pd.Series(["M", "L", None, "M"])
print(sizes.fillna(sizes.mode()[0]).tolist())

# Explanation:
# mode returns a Series because ties are possible.

# Expected Output:
# ['M', 'L', 'M', 'M']
