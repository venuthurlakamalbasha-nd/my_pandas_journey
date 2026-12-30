"""
Program 31: Temperature range per city

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Find the difference between each city's max and min.

Logic:
Aggregate max and min, then subtract.
"""

import pandas as pd

df = pd.DataFrame({"city": ["Leh", "Leh", "Goa", "Goa"],
                   "temp": [-5, 12, 24, 33]})
g = df.groupby("city")["temp"].agg(["min", "max"])
g["range"] = g["max"] - g["min"]
print(g)

# Explanation:
# Named results make the next step simple.

# Expected Output:
#       min  max  range
# city
# Goa    24   33      9
# Leh    -5   12     17
