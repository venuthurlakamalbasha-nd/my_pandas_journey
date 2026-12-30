"""
Program 35: Add a tax rate to products

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Attach the tax rate of each category and compute tax.

Logic:
Left merge on category, then multiply.
"""

import pandas as pd

items = pd.DataFrame({"item": ["Soap", "TV"], "cat": ["daily", "luxury"],
                      "price": [50, 30000]})
rates = pd.DataFrame({"cat": ["daily", "luxury"], "rate": [0.05, 0.28]})
df = items.merge(rates, on="cat", how="left")
df["tax"] = df["price"] * df["rate"]
print(df)

# Explanation:
# A left merge keeps every product.

# Expected Output:
#    item     cat  price  rate     tax
# 0  Soap   daily     50  0.05     2.5
# 1    TV  luxury  30000  0.28  8400.0
