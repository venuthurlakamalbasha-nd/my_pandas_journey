"""
Program 01: Find customers without orders

Topic: Merging and Combining Data
Difficulty: Intermediate

Problem Statement:
List customers who have never ordered.

Logic:
Left merge with indicator=True and keep left_only rows.
"""

import pandas as pd

customers = pd.DataFrame({"cid": [1, 2, 3], "name": ["Ed", "Fay", "Gus"]})
orders = pd.DataFrame({"cid": [2]})

merged = customers.merge(orders, on="cid", how="left", indicator=True)
print(merged.loc[merged["_merge"] == "left_only", "name"].tolist())

# Explanation:
# This is called an anti-join.

# Expected Output:
# ['Ed', 'Gus']
