"""
Program 25: Average per student

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Find each student's average across three tests.

Logic:
Calculate the mean with axis=1.
"""

import pandas as pd

df = pd.DataFrame({"t1": [60, 90], "t2": [70, 80], "t3": [80, 100]},
                  index=["Yash", "Zara"])
print(df.mean(axis=1))

# Explanation:
# axis=1 works across columns.

# Expected Output:
# Yash    70.0
# Zara    90.0
# dtype: float64
