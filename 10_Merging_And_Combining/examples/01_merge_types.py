"""
Example 01: Four types of merge

Topic: Merging and Combining Data

Purpose:
Compare inner, left, right and outer joins.
"""

import pandas as pd

customers = pd.DataFrame({"cid": [1, 2, 3], "name": ["Amy", "Bo", "Cy"]})
orders = pd.DataFrame({"cid": [1, 1, 4], "amount": [250, 100, 80]})

for how in ["inner", "left", "right", "outer"]:
    print(f"--- {how} ---")
    print(customers.merge(orders, on="cid", how=how))

# Expected Output:
# --- inner ---
#    cid name  amount
# 0    1  Amy     250
# 1    1  Amy     100
# --- left ---
#    cid name  amount
# 0    1  Amy   250.0
# 1    1  Amy   100.0
# 2    2   Bo     NaN
# 3    3   Cy     NaN
# --- right ---
#    cid name  amount
# 0    1  Amy     250
# 1    1  Amy     100
# 2    4  NaN      80
# --- outer ---
#    cid name  amount
# 0    1  Amy   250.0
# 1    1  Amy   100.0
# 2    2   Bo     NaN
# 3    3   Cy     NaN
# 4    4  NaN    80.0
