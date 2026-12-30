"""
Example 03: Inspect categories

Topic: Data Inspection

Purpose:
Count and list the values of category columns.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path)

print(df["Category"].unique().tolist())
print(df[["Product", "Category", "Region"]].nunique())
print(df["Region"].value_counts())

# Expected Output:
# ['Electronics', 'Accessories', 'Furniture']
# Product     6
# Category    3
# Region      4
# dtype: int64
# Region
# South    8
# North    6
# West     6
# East     5
# Name: count, dtype: int64
