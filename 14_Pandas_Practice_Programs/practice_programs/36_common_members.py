"""
Program 36: Members of both clubs

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Find people who joined both clubs.

Logic:
Inner merge on name.
"""

import pandas as pd

chess = pd.DataFrame({"name": ["Ali", "Bea", "Cal"]})
music = pd.DataFrame({"name": ["Cal", "Ali", "Dot"]})
print(chess.merge(music, on="name"))

# Explanation:
# Only matching names remain.

# Expected Output:
#   name
# 0  Ali
# 1  Cal
