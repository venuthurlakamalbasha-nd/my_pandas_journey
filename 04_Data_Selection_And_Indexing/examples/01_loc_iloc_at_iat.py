"""
Example 01: loc, iloc, at and iat

Topic: Data Selection and Indexing

Purpose:
Select rows, columns and single cells from employee data.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates().set_index("Employee_ID")

# Label slice includes E03
print(df.loc["E01":"E03", ["Name", "Salary"]])

# Position slice excludes position 2
print(df.iloc[0:2, 0:3])

# One cell by label and by position
print(df.at["E02", "Name"])
print(df.iat[0, 0])

# Expected Output:
#                Name   Salary
# Employee_ID
# E01            Anil  65000.0
# E02          Bhavna  52000.0
# E03          Chetan  88000.0
#                Name Department   Age
# Employee_ID
# E01            Anil         IT  29.0
# E02          Bhavna         HR  34.0
# Bhavna
# Anil
