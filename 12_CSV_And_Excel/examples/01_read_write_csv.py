"""
Example 01: Read and write CSV

Topic: CSV and Excel

Purpose:
Load selected columns, export a cleaned file and read it again.
"""

from pathlib import Path

import pandas as pd

here = Path(__file__).resolve().parent
data = here.parents[1] / "datasets" / "students.csv"
out_dir = here / "output"
out_dir.mkdir(exist_ok=True)

df = pd.read_csv(data, usecols=["Student_ID", "Student_Name", "Marks"])
clean = df.drop_duplicates().dropna(subset=["Marks"])
clean.to_csv(out_dir / "clean_students.csv", index=False)

check = pd.read_csv(out_dir / "clean_students.csv")
print("Rows before and after:", len(df), len(check))
print(check.head(3))

# Expected Output:
# Rows before and after: 17 15
#   Student_ID Student_Name  Marks
# 0        S01        Aarav   88.0
# 1        S02         Diya   95.0
# 2        S03        Kabir   35.0
