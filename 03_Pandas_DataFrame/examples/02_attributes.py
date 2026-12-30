"""
Example 02: DataFrame attributes

Topic: Pandas DataFrame

Purpose:
Look at the size, labels, types and values of a table.
"""

import pandas as pd

df = pd.DataFrame(
    {"Product": ["Pen", "Bag"], "Price": [10, 450]},
    index=["p1", "p2"],
)

print("shape:", df.shape)
print("size:", df.size)
print("ndim:", df.ndim)
print("columns:", df.columns.tolist())
print("index:", df.index.tolist())
print(df.dtypes)
print(df.values)
# One row by label returns a Series
print(df.loc["p2"])

# Expected Output:
# shape: (2, 2)
# size: 4
# ndim: 2
# columns: ['Product', 'Price']
# index: ['p1', 'p2']
# Product      str
# Price      int64
# dtype: object
# [['Pen' 10]
#  ['Bag' 450]]
# Product    Bag
# Price      450
# Name: p2, dtype: object
