"""
Program 01: Find students needing support

Topic: Data Selection and Indexing
Difficulty: Intermediate

Problem Statement:
List students with marks below 40 or attendance below 70.

Logic:
Combine two conditions with the OR operator.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "students.csv"
df = pd.read_csv(path)

mask = (df["Marks"] < 40) | (df["Attendance"] < 70)
print(df.loc[mask, ["Student_Name", "Marks", "Attendance"]])

# Explanation:
# A row is kept when at least one condition is True.

# Expected Output:
#    Student_Name  Marks  Attendance
# 2         Kabir   35.0        68.0
# 6        Vivaan   29.0        60.0
# 13        Nisha   39.0        83.0
