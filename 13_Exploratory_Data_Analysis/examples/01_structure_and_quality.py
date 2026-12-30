"""
Example 01: Structure, missing values and duplicates

Topic: Exploratory Data Analysis

Purpose:
Run the first quality checks of an EDA.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path)

print("Shape:", df.shape)
print(df.dtypes)
print("Missing:")
print(df.isna().sum())
print("Missing percent:")
print(df.isna().mean().mul(100).round(1))
print("Duplicate rows:", df.duplicated().sum())

# Expected Output:
# Shape: (17, 8)
# Employee_ID         str
# Name                str
# Department          str
# Age             float64
# Gender              str
# Salary          float64
# Joining_Date        str
# Experience      float64
# dtype: object
# Missing:
# Employee_ID     0
# Name            0
# Department      1
# Age             1
# Gender          0
# Salary          1
# Joining_Date    0
# Experience      1
# dtype: int64
# Missing percent:
# Employee_ID     0.0
# Name            0.0
# Department      5.9
# Age             5.9
# Gender          0.0
# Salary          5.9
# Joining_Date    0.0
# Experience      5.9
# dtype: float64
# Duplicate rows: 1
