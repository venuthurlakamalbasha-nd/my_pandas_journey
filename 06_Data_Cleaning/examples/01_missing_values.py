"""
Example 01: Detect, drop and fill missing values

Topic: Data Cleaning

Purpose:
Practise isnull, isna, notnull, notna, dropna and fillna.
"""

import numpy as np
import pandas as pd

df = pd.DataFrame({"Name": ["Ali", "Bina", "Carl"],
                   "Age": [25, np.nan, 31],
                   "City": ["Surat", "Kochi", None]})

# isnull() is another name for isna()
print(df.isna().sum())
print(df.isnull().equals(df.isna()))

# notnull() is another name for notna()
print(df.loc[df["Age"].notna(), "Name"].tolist())
print(df["City"].notnull().tolist())

# Option 1: remove rows with any missing value
print(df.dropna())

# Option 2: fill each column with a suitable value
filled = df.fillna({"Age": df["Age"].median(), "City": "Unknown"})
print(filled)

# Expected Output:
# Name    0
# Age     1
# City    1
# dtype: int64
# True
# ['Ali', 'Carl']
# [True, True, False]
#   Name   Age   City
# 0  Ali  25.0  Surat
#    Name   Age     City
# 0   Ali  25.0    Surat
# 1  Bina  28.0    Kochi
# 2  Carl  31.0  Unknown
