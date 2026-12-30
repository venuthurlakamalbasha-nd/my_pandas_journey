"""
Example 01: First look at a dataset

Topic: Data Inspection

Purpose:
Check rows, size and column names of an unfamiliar file.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path)

print("Shape:", df.shape)
print(df.columns.tolist())
print(df.index)
print(df[["Order_ID", "Product", "Sales"]].head(3))
print(df[["Order_ID", "Product", "Sales"]].tail(3))
# random_state gives the same sample on every run
print(df[["Order_ID", "Product"]].sample(3, random_state=42))

# Expected Output:
# Shape: (25, 8)
# ['Order_ID', 'Product', 'Category', 'Quantity', 'Price', 'Sales', 'Order_Date', 'Region']
# RangeIndex(start=0, stop=25, step=1)
#    Order_ID Product     Sales
# 0      1001  Laptop  110000.0
# 1      1002   Mouse    5000.0
# 2      1003    Desk   21000.0
#     Order_ID   Product    Sales
# 22      1023     Chair  22500.0
# 23      1024  Keyboard  10500.0
# 24      1005  Keyboard  12000.0
#     Order_ID  Product
# 8       1009  Monitor
# 16      1017   Laptop
# 0       1001   Laptop
