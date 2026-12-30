"""
Program 22: Use the category type

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Store clothing sizes in their natural order.

Logic:
Create an ordered categorical type.
"""

import pandas as pd

order = pd.CategoricalDtype(["S", "M", "L"], ordered=True)
sizes = pd.Series(["L", "S", "M"]).astype(order)
print(sizes.sort_values().tolist())

# Explanation:
# Sorting follows S, M, L and not the alphabet.

# Expected Output:
# ['S', 'M', 'L']
