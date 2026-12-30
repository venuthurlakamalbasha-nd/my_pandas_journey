"""
Example 03: query() and sorting

Topic: Data Selection and Indexing

Purpose:
Filter with a readable expression and sort the result.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates()

min_salary = 60000
# @ refers to a Python variable
result = df.query("Department == 'IT' and Salary > @min_salary")

# Highest salary first
print(result[["Name", "Salary"]].sort_values("Salary", ascending=False))

# Expected Output:
#     Name   Salary
# 5  Gauri  99000.0
# 9  Komal  82000.0
# 0   Anil  65000.0
