"""
Example 03: Inconsistent text and outliers

Topic: Data Cleaning

Purpose:
Standardize text and flag unusual values with the IQR rule.
"""

import pandas as pd

df = pd.DataFrame({
    "City": [" mumbai", "Mumbai ", "MUMBAI", "Delhi", "delhi "],
    "Bill": [200, 220, 210, 230, 5000],
})

# Trim spaces and use one letter case
df["City"] = df["City"].str.strip().str.title()

q1 = df["Bill"].quantile(0.25)
q3 = df["Bill"].quantile(0.75)
iqr = q3 - q1
# Flag, do not delete, so that someone can check the value
df["Outlier"] = ~df["Bill"].between(q1 - 1.5 * iqr, q3 + 1.5 * iqr)
print(df)

# Expected Output:
#      City  Bill  Outlier
# 0  Mumbai   200    False
# 1  Mumbai   220    False
# 2  Mumbai   210    False
# 3   Delhi   230    False
# 4   Delhi  5000     True
