"""
Program 01: Write a quality report function

Topic: Data Inspection
Difficulty: Intermediate

Problem Statement:
Summarize type, missing count and distinct count for every column.

Logic:
Put three column-wise results into one DataFrame.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path)

report = pd.DataFrame({"type": df.dtypes.astype(str),
                       "missing": df.isna().sum(),
                       "unique": df.nunique()})
print(report)

# Explanation:
# The column names become the report index.

# Expected Output:
#                  type  missing  unique
# Employee_ID       str        0      16
# Name              str        0      16
# Department        str        1       4
# Age           float64        1      14
# Gender            str        0       2
# Salary        float64        1      15
# Joining_Date      str        0      16
# Experience    float64        1      14
