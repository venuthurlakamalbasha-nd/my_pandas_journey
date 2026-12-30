"""
Program 48: Small cleaning pipeline

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Clean names, ages and repeated rows in one flow.

Logic:
Fix text first so hidden duplicates become visible.
"""

import pandas as pd

raw = pd.DataFrame({"name": [" leo", "Leo ", "MIA"],
                    "age": ["30", "30", "?"]})
clean = raw.assign(
    name=raw["name"].str.strip().str.title(),
    age=pd.to_numeric(raw["age"], errors="coerce"),
).drop_duplicates()
print(clean)

# Explanation:
# Order matters: standardize before removing duplicates.

# Expected Output:
#   name   age
# 0  Leo  30.0
# 2  Mia   NaN
