"""
Program 42: Extract numbers from codes

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Get the number inside product codes.

Logic:
Capture digits with str.extract.
"""

import pandas as pd

codes = pd.Series(["SKU-104-A", "SKU-27-B"])
print(codes.str.extract(r"(\d+)", expand=False).astype(int).tolist())

# Explanation:
# expand=False returns a Series.

# Expected Output:
# [104, 27]
