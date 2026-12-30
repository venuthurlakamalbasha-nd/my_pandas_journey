"""
Example 03: Rename, replace and select

Topic: Data Manipulation

Purpose:
Change column names and coded values, then pick records.
"""

import pandas as pd

df = pd.DataFrame({"nm": ["Lata", "Manu"], "g": ["F", "M"]})

df = df.rename(columns={"nm": "Name", "g": "Gender"})
df = df.replace({"Gender": {"F": "Female", "M": "Male"}})
df.columns = df.columns.str.lower()
print(df)
print(df[df["gender"] == "Female"])

# Expected Output:
#    name  gender
# 0  Lata  Female
# 1  Manu    Male
#    name  gender
# 0  Lata  Female
