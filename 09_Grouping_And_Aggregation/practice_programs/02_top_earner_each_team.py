"""
Program 02: Top earner in each department

Topic: Grouping and Aggregation
Difficulty: Intermediate

Problem Statement:
Show the highest-paid employee of every department.

Logic:
Use idxmax within each group, then select those rows.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates()

rows = df.groupby("Department")["Salary"].idxmax()
print(df.loc[rows, ["Department", "Name", "Salary"]])

# Explanation:
# The returned row labels let us keep the full records.

# Expected Output:
#    Department    Name   Salary
# 2     Finance  Chetan  88000.0
# 15         HR   Qasim  67000.0
# 5          IT   Gauri  99000.0
# 10      Sales  Lokesh  72000.0
