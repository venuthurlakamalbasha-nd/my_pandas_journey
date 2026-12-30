"""
Program 01: Rank players

Topic: Data Manipulation
Difficulty: Intermediate

Problem Statement:
Sort players by score and add a rank number.

Logic:
Use rank with method min so tied players share a rank.
"""

import pandas as pd

df = pd.DataFrame({"Player": ["A", "B", "C"], "Score": [40, 75, 75]})
df["Rank"] = df["Score"].rank(method="min", ascending=False).astype(int)
print(df.sort_values(["Rank", "Player"]).reset_index(drop=True))

# Explanation:
# Sorting after ranking presents a leaderboard.

# Expected Output:
#   Player  Score  Rank
# 0      B     75     1
# 1      C     75     1
# 2      A     40     3
