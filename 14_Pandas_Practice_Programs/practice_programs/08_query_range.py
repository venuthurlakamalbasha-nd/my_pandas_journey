"""
Program 08: Price range with query

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Find phones priced from 10000 to 20000.

Logic:
Write both limits in one query expression.
"""

import pandas as pd

phones = pd.DataFrame({"model": ["A1", "B2", "C3"],
                       "price": [8999, 15999, 24999]})
print(phones.query("10000 <= price <= 20000"))

# Explanation:
# query supports chained comparisons.

# Expected Output:
#   model  price
# 1    B2  15999
