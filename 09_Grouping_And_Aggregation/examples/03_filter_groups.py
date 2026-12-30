"""
Example 03: Filter groups and customer totals

Topic: Grouping and Aggregation

Purpose:
Keep only the customers whose total purchases pass a limit.
"""

import pandas as pd

orders = pd.DataFrame({"Customer": ["Ravi", "Sana", "Ravi", "Tom", "Sana"],
                       "Amount": [500, 200, 700, 150, 100]})

totals = orders.groupby("Customer", as_index=False)["Amount"].sum()
print(totals)

# filter keeps every original row of a qualifying group
big = orders.groupby("Customer").filter(lambda g: g["Amount"].sum() > 250)
print(big)

# Expected Output:
#   Customer  Amount
# 0     Ravi    1200
# 1     Sana     300
# 2      Tom     150
#   Customer  Amount
# 0     Ravi     500
# 1     Sana     200
# 2     Ravi     700
# 4     Sana     100
