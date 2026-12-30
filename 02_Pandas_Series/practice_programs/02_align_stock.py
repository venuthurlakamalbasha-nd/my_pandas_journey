"""
Program 02: Add two stock lists

Topic: Pandas Series
Difficulty: Intermediate

Problem Statement:
Combine stock from two shops when some products differ.

Logic:
Use add() with fill_value=0 so a missing product counts as zero.
"""

import pandas as pd

shop_a = pd.Series({"apple": 10, "mango": 5})
shop_b = pd.Series({"mango": 7, "kiwi": 3})

# fill_value avoids NaN for products found in only one shop
total = shop_a.add(shop_b, fill_value=0).astype(int)
print(total)

# Explanation:
# Series are aligned by label, not by position.

# Expected Output:
# apple    10
# kiwi      3
# mango    12
# dtype: int64
