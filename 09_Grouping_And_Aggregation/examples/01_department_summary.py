"""
Example 01: Department-wise summaries

Topic: Grouping and Aggregation

Purpose:
Find employee count, total salary and average salary per department.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates()
df["Department"] = df["Department"].fillna("Unknown")

group = df.groupby("Department")
print(group.size())
print(group["Salary"].sum())
print(group["Salary"].mean().round(0))
# Several functions together
print(group["Salary"].agg(["count", "min", "max"]))

# Expected Output:
# Department
# Finance    3
# HR         3
# IT         5
# Sales      4
# Unknown    1
# dtype: int64
# Department
# Finance    228000.0
# HR         164000.0
# IT         352000.0
# Sales      178000.0
# Unknown     54000.0
# Name: Salary, dtype: float64
# Department
# Finance    76000.0
# HR         54667.0
# IT         70400.0
# Sales      59333.0
# Unknown    54000.0
# Name: Salary, dtype: float64
#             count      min      max
# Department
# Finance         3  61000.0  88000.0
# HR              3  45000.0  67000.0
# IT              5  48000.0  99000.0
# Sales           3  50000.0  72000.0
# Unknown         1  54000.0  54000.0
