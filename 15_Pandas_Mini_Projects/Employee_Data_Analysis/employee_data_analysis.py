"""
Mini Project 3: Employee Data Analysis

Purpose:
Clean employee records and analyze salary, experience and workforce
distribution.
"""

from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"

# Step 1: Load the data
raw = pd.read_csv(HERE / "employees.csv", parse_dates=["Joining_Date"])

# Step 2: Inspect the dataset
print("Shape:", raw.shape)
print(raw.dtypes)
print("\nMissing values:")
print(raw.isna().sum())

# Step 3: Clean the data
df = raw.drop_duplicates(subset="Employee_ID").copy()
df["Department"] = df["Department"].fillna("Unknown")
df["Age"] = df["Age"].fillna(df["Age"].median()).astype(int)
# Salary and Experience stay missing: guessed values would distort
# pay analysis. Pandas skips them in calculations.

# Step 4: Average salary
print("\nEmployees:", len(df))
print("Average salary:", round(df["Salary"].mean(), 2))
print("Median salary:", df["Salary"].median())

# Step 5: Department-wise salary analysis
departments = df.groupby("Department").agg(
    employees=("Employee_ID", "count"),
    salaries_known=("Salary", "count"),
    average_salary=("Salary", "mean"),
    highest_salary=("Salary", "max"),
    average_experience=("Experience", "mean"),
).round(1)
print("\nDepartment summary:")
print(departments.to_string())

# Step 6: Highest-paid employees
print("\nTop 3 salaries:")
top = df.nlargest(3, "Salary")[["Name", "Department", "Salary"]]
print(top.to_string(index=False))

# Step 7: More than 5 years of experience
experienced = df[df["Experience"] > 5]
print("\nEmployees with more than 5 years:", len(experienced))
print(experienced["Name"].tolist())

# Step 8: Employee distribution
print("\nGender by department:")
print(pd.crosstab(df["Department"], df["Gender"]))
bands = pd.cut(df["Age"], bins=[0, 29, 39, 120],
               labels=["Under 30", "30-39", "40 and above"])
print("\nAge bands:")
print(bands.value_counts(sort=False))
print("\nJoinings per year:")
print(df["Joining_Date"].dt.year.value_counts().sort_index())

# Step 9: Export summary reports
OUTPUT.mkdir(exist_ok=True)
df.to_csv(OUTPUT / "clean_employees.csv", index=False)
departments.to_csv(OUTPUT / "department_report.csv")

# Expected Output:
# Shape: (17, 8)
# Employee_ID                str
# Name                       str
# Department                 str
# Age                    float64
# Gender                     str
# Salary                 float64
# Joining_Date    datetime64[us]
# Experience             float64
# dtype: object
#
# Missing values:
# Employee_ID     0
# Name            0
# Department      1
# Age             1
# Gender          0
# Salary          1
# Joining_Date    0
# Experience      1
# dtype: int64
#
# Employees: 16
# Average salary: 65066.67
# Median salary: 61000.0
#
# Department summary:
#             employees  salaries_known  average_salary  highest_salary  average_experience
# Department
# Finance             3               3         76000.0         88000.0                11.0
# HR                  3               3         54666.7         67000.0                 8.7
# IT                  5               5         70400.0         99000.0                 7.0
# Sales               4               3         59333.3         72000.0                 9.3
# Unknown             1               1         54000.0         54000.0                 6.0
#
# Top 3 salaries:
#   Name Department  Salary
#  Gauri         IT 99000.0
# Chetan    Finance 88000.0
#  Komal         IT 82000.0
#
# Employees with more than 5 years: 10
# ['Anil', 'Bhavna', 'Chetan', 'Farhan', 'Gauri', 'Komal', 'Lokesh', 'Mitali', 'Ojas', 'Qasim']
#
# Gender by department:
# Gender      Female  Male
# Department
# Finance          2     1
# HR               1     2
# IT               3     2
# Sales            1     3
# Unknown          0     1
#
# Age bands:
# Age
# Under 30        6
# 30-39           8
# 40 and above    2
# Name: count, dtype: int64
#
# Joinings per year:
# Joining_Date
# 2014    1
# 2015    1
# 2016    1
# 2017    1
# 2018    1
# 2019    2
# 2020    1
# 2021    2
# 2022    2
# 2023    2
# 2024    1
# 2025    1
# Name: count, dtype: int64
