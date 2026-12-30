"""
Program 47: Export a filtered list to Excel

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Save products that need restocking and read the file back.

Logic:
Filter, call to_excel, then read_excel.
"""

from pathlib import Path

import pandas as pd

out_dir = Path(__file__).resolve().parent / "output"
out_dir.mkdir(exist_ok=True)
df = pd.DataFrame({"item": ["Glue", "Tape"], "stock": [2, 40]})
df[df["stock"] < 5].to_excel(out_dir / "restock.xlsx", index=False)
print(pd.read_excel(out_dir / "restock.xlsx"))

# Explanation:
# The output folder is next to the script.

# Expected Output:
#    item  stock
# 0  Glue      2
