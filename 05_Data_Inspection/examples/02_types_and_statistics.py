"""
Example 02: Types, statistics and memory

Topic: Data Inspection

Purpose:
Check data types, missing counts, statistics and memory use.
"""

from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path)

df.info(memory_usage=False)
print(df.dtypes)
print(df[["Quantity", "Price", "Sales"]].describe().round(1))
print(df[["Quantity", "Price"]].memory_usage(index=False))

# Expected Output:
# <class 'pandas.DataFrame'>
# RangeIndex: 25 entries, 0 to 24
# Data columns (total 8 columns):
#  #   Column      Non-Null Count  Dtype
# ---  ------      --------------  -----
#  0   Order_ID    25 non-null     int64
#  1   Product     25 non-null     str
#  2   Category    25 non-null     str
#  3   Quantity    24 non-null     float64
#  4   Price       24 non-null     float64
#  5   Sales       24 non-null     float64
#  6   Order_Date  25 non-null     str
#  7   Region      25 non-null     str
# dtypes: float64(3), int64(1), str(4)Order_ID        int64
# Product           str
# Category          str
# Quantity      float64
# Price         float64
# Sales         float64
# Order_Date        str
# Region            str
# dtype: object
#        Quantity    Price     Sales
# count      24.0     24.0      24.0
# mean        6.0  15291.7   43979.2
# std         4.6  21171.1   54721.5
# min         1.0    500.0    2500.0
# 25%         3.0   1500.0   11625.0
# 50%         4.5   5750.0   21750.0
# 75%         8.0  12000.0   49750.0
# max        20.0  55000.0  220000.0
# Quantity    200
# Price       200
# dtype: int64
