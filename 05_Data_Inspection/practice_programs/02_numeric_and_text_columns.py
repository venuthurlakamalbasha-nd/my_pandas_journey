"""
Program 02: Separate numeric and text columns

Topic: Data Inspection
Difficulty: Beginner

Problem Statement:
List which columns are numeric and which are not.

Logic:
Use select_dtypes to include or exclude numbers.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "students.csv"
df = pd.read_csv(path)

print("Numeric:", df.select_dtypes(include="number").columns.tolist())
print("Other:", df.select_dtypes(exclude="number").columns.tolist())

# Explanation:
# Knowing column types tells you which calculations make sense.

# Expected Output:
# Numeric: ['Marks', 'Attendance']
# Other: ['Student_ID', 'Student_Name', 'Gender', 'Department', 'Subject']
