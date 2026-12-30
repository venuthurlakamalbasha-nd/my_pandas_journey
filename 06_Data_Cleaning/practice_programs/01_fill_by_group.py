"""
Program 01: Fill missing salary by department

Topic: Data Cleaning
Difficulty: Intermediate

Problem Statement:
Replace a missing salary with the median of that department.

Logic:
Use groupby with transform to get a department median for every row.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates()

median = df.groupby("Department")["Salary"].transform("median")
df["Salary"] = df["Salary"].fillna(median)
print(df.loc[df["Name"] == "Harish", ["Name", "Department", "Salary"]])

# Explanation:
# A group median is more realistic than one value for everybody.

# Expected Output:
#      Name Department   Salary
# 6  Harish      Sales  56000.0
