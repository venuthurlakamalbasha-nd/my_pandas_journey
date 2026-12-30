"""
Program 19: Standardize headers

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Convert messy headers to snake_case.

Logic:
Strip, lower and replace spaces.
"""

import pandas as pd

df = pd.DataFrame(columns=[" First Name", "Total Amount "])
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# Explanation:
# String methods also work on column names.

# Expected Output:
# ['first_name', 'total_amount']
