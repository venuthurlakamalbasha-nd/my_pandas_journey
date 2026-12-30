"""
Program 01: Calculate a bill

Topic: Pandas DataFrame
Difficulty: Beginner

Problem Statement:
Add an amount column to a bill and find the grand total.

Logic:
Multiply quantity by rate, then sum the new column.
"""

import pandas as pd

bill = pd.DataFrame({"Item": ["Tea", "Cake"], "Qty": [3, 2],
                     "Rate": [20, 50]})
bill["Amount"] = bill["Qty"] * bill["Rate"]
print(bill)
print("Grand total:", bill["Amount"].sum())

# Explanation:
# Column arithmetic works row by row without a loop.

# Expected Output:
#    Item  Qty  Rate  Amount
# 0   Tea    3    20      60
# 1  Cake    2    50     100
# Grand total: 160
