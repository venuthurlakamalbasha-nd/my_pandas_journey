"""
Program 02: Find the strongest relationship

Topic: Exploratory Data Analysis
Difficulty: Intermediate

Problem Statement:
Which column is most related to exam score?

Logic:
Correlate every column with score and sort by absolute size.
"""

import pandas as pd

df = pd.DataFrame({"hours": [1, 2, 3, 4, 5],
                   "absences": [6, 5, 5, 2, 1],
                   "score": [40, 50, 62, 70, 85]})
corr = df.corr()["score"].drop("score")
print(corr.sort_values(key=abs, ascending=False).round(2))

# Explanation:
# The sign shows direction and the absolute value shows strength.

# Expected Output:
# hours       1.00
# absences   -0.94
# Name: score, dtype: float64
