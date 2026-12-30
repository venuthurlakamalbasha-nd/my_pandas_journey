"""
Example 02: Numeric and categorical analysis

Topic: Exploratory Data Analysis

Purpose:
Summarize numbers, categories, correlation and outliers.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates()

print(df[["Age", "Salary", "Experience"]].describe().round(1))
print(df["Department"].value_counts(normalize=True).round(2))
print(df[["Age", "Salary", "Experience"]].corr().round(2))

q1, q3 = df["Salary"].quantile([0.25, 0.75])
upper = q3 + 1.5 * (q3 - q1)
lower = q1 - 1.5 * (q3 - q1)
outliers = df[(df["Salary"] < lower) | (df["Salary"] > upper)]
print("Salary outliers:", len(outliers))

# Expected Output:
#         Age   Salary  Experience
# count  15.0     15.0        15.0
# mean   32.7  65066.7         8.5
# std     6.1  15975.3         5.5
# min    24.0  45000.0         1.0
# 25%    28.5  53000.0         4.5
# 50%    31.0  61000.0         7.0
# 75%    37.0  75500.0        12.5
# max    45.0  99000.0        20.0
# Department
# IT         0.33
# Sales      0.27
# HR         0.20
# Finance    0.20
# Name: proportion, dtype: float64
#              Age  Salary  Experience
# Age         1.00    0.67        1.00
# Salary      0.67    1.00        0.71
# Experience  1.00    0.71        1.00
# Salary outliers: 0
