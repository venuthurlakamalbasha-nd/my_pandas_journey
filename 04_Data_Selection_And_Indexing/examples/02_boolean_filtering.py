"""
Example 02: Boolean filtering

Topic: Data Selection and Indexing

Purpose:
Filter students with one or several conditions, isin and between.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "students.csv"
df = pd.read_csv(path).drop_duplicates()
cols = ["Student_Name", "Marks", "Attendance"]

# Single condition
print(df.loc[df["Marks"] > 85, cols])

# Both conditions must be True
print(df.loc[(df["Marks"] > 80) & (df["Attendance"] > 95), cols])

# Match any value from a list
print(df.loc[df["Student_Name"].isin(["Meera", "Arun"]), cols])

# Range including both ends
print(df.loc[df["Marks"].between(55, 65), cols])

# Expected Output:
#    Student_Name  Marks  Attendance
# 0         Aarav   88.0        92.0
# 1          Diya   95.0        96.0
# 9          Sara   90.0        94.0
# 14         Arun   92.0        98.0
#    Student_Name  Marks  Attendance
# 1          Diya   95.0        96.0
# 14         Arun   92.0        98.0
#    Student_Name  Marks  Attendance
# 3         Meera   72.0        81.0
# 14         Arun   92.0        98.0
#    Student_Name  Marks  Attendance
# 8         Arjun   58.0        77.0
# 12        Rahul   63.0        79.0
# 15        Kavya   55.0        70.0
