"""
Example 03: Working with columns

Topic: Pandas DataFrame

Purpose:
Select, add, update, rename, convert and delete columns.
"""

import pandas as pd

df = pd.DataFrame({"Item": ["Pen", "Bag"], "Price": [10, 450],
                   "Qty": [20, 2]})

# Select one column, then several
print(df["Item"])
print(df[["Item", "Price"]])

# Add a column
df["Total"] = df["Price"] * df["Qty"]

# Update a column (10% price increase for display)
df["Price"] = df["Price"] * 1.1

# Rename and change type
df = df.rename(columns={"Qty": "Quantity"})
df["Quantity"] = df["Quantity"].astype("float")

# Delete a column
df = df.drop(columns=["Total"])
print(df.round(2))
print(df.dtypes)

# Expected Output:
# 0    Pen
# 1    Bag
# Name: Item, dtype: str
#   Item  Price
# 0  Pen     10
# 1  Bag    450
#   Item  Price  Quantity
# 0  Pen   11.0      20.0
# 1  Bag  495.0       2.0
# Item            str
# Price       float64
# Quantity    float64
# dtype: object
