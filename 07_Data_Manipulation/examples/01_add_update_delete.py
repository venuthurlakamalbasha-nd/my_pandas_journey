"""
Example 01: Add, update and delete

Topic: Data Manipulation

Purpose:
Change the rows and columns of a stock table.
"""

import pandas as pd

df = pd.DataFrame({"Item": ["Pen", "Bag"], "Stock": [50, 8]})

# Add a row
new_row = pd.DataFrame({"Item": ["Cup"], "Stock": [0]})
df = pd.concat([df, new_row], ignore_index=True)

# Add columns
df["Reorder"] = df["Stock"] < 10
df.insert(0, "Code", ["A1", "A2", "A3"])

# Update one record
df.loc[df["Item"] == "Bag", "Stock"] = 25
print(df)

# Delete a row and a column
df = df.drop(index=df[df["Stock"] == 0].index)
df = df.drop(columns="Reorder")
print(df)

# Expected Output:
#   Code Item  Stock  Reorder
# 0   A1  Pen     50    False
# 1   A2  Bag     25     True
# 2   A3  Cup      0     True
#   Code Item  Stock
# 0   A1  Pen     50
# 1   A2  Bag     25
