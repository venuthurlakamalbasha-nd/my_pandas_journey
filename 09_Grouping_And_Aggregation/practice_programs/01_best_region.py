"""
Program 01: Find the best region

Topic: Grouping and Aggregation
Difficulty: Intermediate

Problem Statement:
Which region earned the highest recorded sales?

Logic:
Sum sales per region and use idxmax for the label.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path).drop_duplicates()

totals = df.groupby("Region")["Sales"].sum()
print(totals.idxmax(), totals.max())

# Explanation:
# idxmax returns the index label of the largest value.

# Expected Output:
# South 413500.0
