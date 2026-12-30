"""
Example 02: Duplicates, replace and data types

Topic: Data Cleaning

Purpose:
Remove repeated rows and convert messy text into numbers.
"""

import pandas as pd

raw = pd.DataFrame({"ord id": [1, 2, 2, 3],
                    "amt": ["100", "250", "250", "not available"],
                    "paid": ["Y", "N", "N", "Y"]})

print(raw.duplicated().tolist())
df = raw.drop_duplicates().reset_index(drop=True)

# Clear column names
df = df.rename(columns={"ord id": "order_id", "amt": "amount"})

# Invalid text becomes NaN
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["paid"] = df["paid"].replace({"Y": "Yes", "N": "No"})
df["order_id"] = df["order_id"].astype("str")
print(df)
print(df.dtypes)

# Expected Output:
# [False, False, True, False]
#   order_id  amount paid
# 0        1   100.0  Yes
# 1        2   250.0   No
# 2        3     NaN  Yes
# order_id        str
# amount      float64
# paid            str
# dtype: object
