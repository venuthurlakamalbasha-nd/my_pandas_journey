"""
Example 01: Creating Series

Topic: Pandas Series

Purpose:
Create a Series from a list, a dictionary and with custom labels.
"""

import pandas as pd

# From a list: the index starts at 0
from_list = pd.Series([10, 20, 30])

# From a dictionary: keys become the index
from_dict = pd.Series({"Jan": 500, "Feb": 650})

# With a custom index
custom = pd.Series([88, 92], index=["Asha", "Ben"], name="Marks")

print(from_list)
print(from_dict)
print(custom)

# Expected Output:
# 0    10
# 1    20
# 2    30
# dtype: int64
# Jan    500
# Feb    650
# dtype: int64
# Asha    88
# Ben     92
# Name: Marks, dtype: int64
