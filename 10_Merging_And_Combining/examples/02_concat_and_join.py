"""
Example 02: concat() and join()

Topic: Merging and Combining Data

Purpose:
Stack tables and join them on their index.
"""

import pandas as pd

jan = pd.DataFrame({"item": ["pen"], "qty": [5]})
feb = pd.DataFrame({"item": ["bag"], "qty": [2]})

# Stack rows
print(pd.concat([jan, feb], ignore_index=True))

# Place side by side
print(pd.concat([jan, feb], axis=1))

# join matches on the index
price = pd.DataFrame({"price": [10, 500]}, index=["pen", "bag"])
stock = pd.DataFrame({"stock": [40]}, index=["pen"])
print(price.join(stock, how="left"))

# Expected Output:
#   item  qty
# 0  pen    5
# 1  bag    2
#   item  qty item  qty
# 0  pen    5  bag    2
#      price  stock
# pen     10   40.0
# bag    500    NaN
