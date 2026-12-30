"""
Example 02: apply() and map()

Topic: Pandas Functions

Purpose:
Run custom logic on values, rows and whole tables.
"""

import pandas as pd

df = pd.DataFrame({"maths": [80, 35], "science": [70, 55]})

# Series.map: one value at a time
print(df["maths"].map(lambda m: "Pass" if m >= 40 else "Fail"))

# DataFrame.apply: axis=1 passes one row at a time
print(df.apply(lambda row: row.max() - row.min(), axis=1))


def add_percent(value):
    """Return the value as percentage text."""
    return f"{value}%"


# Version-aware element-wise operation
if hasattr(pd.DataFrame, "map"):
    print(df.map(add_percent))  # pandas 2.1 and later
else:
    print(df.applymap(add_percent))  # older pandas

# Expected Output:
# 0    Pass
# 1    Fail
# Name: maths, dtype: str
# 0    10
# 1    20
# dtype: int64
#   maths science
# 0   80%     70%
# 1   35%     55%
