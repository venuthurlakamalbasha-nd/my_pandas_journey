"""
Example 02: Convert and extract dates

Topic: String and Date Operations

Purpose:
Convert text to dates, then get year, month, day and weekday.
"""

import pandas as pd

df = pd.DataFrame({"joined": ["2025-11-20", "2024-02-05", "2026-07-14"]})
df["joined"] = pd.to_datetime(df["joined"], format="%Y-%m-%d")

df["year"] = df["joined"].dt.year
df["month"] = df["joined"].dt.month
df["day"] = df["joined"].dt.day
df["weekday"] = df["joined"].dt.day_name()
print(df.sort_values("joined"))

# Expected Output:
#       joined  year  month  day   weekday
# 1 2024-02-05  2024      2    5    Monday
# 0 2025-11-20  2025     11   20  Thursday
# 2 2026-07-14  2026      7   14   Tuesday
