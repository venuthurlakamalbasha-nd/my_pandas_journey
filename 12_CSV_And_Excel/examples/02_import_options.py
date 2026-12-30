"""
Example 02: Skip rows and handle missing values

Topic: CSV and Excel

Purpose:
Read a messy file that has a title line and custom missing markers.
"""

from io import StringIO

import pandas as pd

# StringIO lets text behave like a file
text = StringIO("""Monthly stock report
code,item,stock
001,Pen,40
002,Bag,missing
003,Cup,-
""")

df = pd.read_csv(text, skiprows=1, na_values=["missing", "-"],
                 dtype={"code": str})
print(df)
print(df.isna().sum())

# Expected Output:
#   code item  stock
# 0  001  Pen   40.0
# 1  002  Bag    NaN
# 2  003  Cup    NaN
# code     0
# item     0
# stock    2
# dtype: int64
