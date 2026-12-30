"""
Example 01: Ways to create a DataFrame

Topic: Pandas DataFrame

Purpose:
Build DataFrames from a dictionary of lists, a list of records, a NumPy
array and a CSV file.
"""

from pathlib import Path

import numpy as np
import pandas as pd

# Dictionary of lists: one list per column
by_column = pd.DataFrame({"ID": [1, 2], "City": ["Pune", "Agra"]})

# List of dictionaries: one dictionary per row
by_row = pd.DataFrame([{"ID": 3, "City": "Goa"}])

# NumPy array: supply the column names
from_array = pd.DataFrame(np.array([[1, 2], [3, 4]]), columns=["A", "B"])

# CSV file
path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
employees = pd.read_csv(path)

print(by_column)
print(by_row)
print(from_array)
print(employees[["Name", "Department"]].head(3))

# Expected Output:
#    ID  City
# 0   1  Pune
# 1   2  Agra
#    ID City
# 0   3  Goa
#    A  B
# 0  1  2
# 1  3  4
#      Name Department
# 0    Anil         IT
# 1  Bhavna         HR
# 2  Chetan    Finance
