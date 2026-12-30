"""
Program 02: Give a raise to one team

Topic: Data Selection and Indexing
Difficulty: Intermediate

Problem Statement:
Increase salaries in the HR department by 5 percent.

Logic:
Build a mask, then update the salary of only those rows with loc.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates()

hr = df["Department"] == "HR"
df["Salary"] = df["Salary"].astype("float")
df.loc[hr, "Salary"] = (df.loc[hr, "Salary"] * 1.05).round()
print(df.loc[hr, ["Name", "Salary"]])

# Explanation:
# Using one loc call changes the original DataFrame safely.

# Expected Output:
#       Name   Salary
# 1   Bhavna  54600.0
# 8    Jatin  47250.0
# 15   Qasim  70350.0
