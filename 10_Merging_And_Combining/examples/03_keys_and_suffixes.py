"""
Example 03: Several keys and duplicate column names

Topic: Merging and Combining Data

Purpose:
Merge on two columns and control repeated names.
"""

import pandas as pd

target = pd.DataFrame({"region": ["N", "N"], "month": ["Jan", "Feb"],
                       "sales": [100, 120]})
actual = pd.DataFrame({"region": ["N", "N"], "month": ["Jan", "Feb"],
                       "sales": [90, 150]})

result = target.merge(actual, on=["region", "month"],
                      suffixes=("_target", "_actual"),
                      validate="one_to_one")
result["gap"] = result["sales_actual"] - result["sales_target"]
print(result)

# Expected Output:
#   region month  sales_target  sales_actual  gap
# 0      N   Jan           100            90  -10
# 1      N   Feb           120           150   30
