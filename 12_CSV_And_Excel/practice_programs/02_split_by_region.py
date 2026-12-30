"""
Program 02: Export one file per region

Topic: CSV and Excel
Difficulty: Intermediate

Problem Statement:
Create a separate CSV file for every sales region.

Logic:
Loop over the groups and save each one.
"""

from pathlib import Path

import pandas as pd

here = Path(__file__).resolve().parent
out_dir = here / "output"
out_dir.mkdir(exist_ok=True)
df = pd.read_csv(here.parents[1] / "datasets" / "sales.csv")

for region, rows in df.drop_duplicates().groupby("Region"):
    rows.to_csv(out_dir / f"{region.lower()}_sales.csv", index=False)
    print(region, len(rows))

# Explanation:
# A loop is suitable here because each step writes a file.

# Expected Output:
# East 5
# North 6
# South 7
# West 6
