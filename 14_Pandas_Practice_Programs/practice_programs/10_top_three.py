"""
Program 10: Top three scores

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Show the three highest scores.

Logic:
Use nlargest.
"""

import pandas as pd

df = pd.DataFrame({"name": list("ABCDE"), "score": [55, 91, 78, 88, 62]})
print(df.nlargest(3, "score"))

# Explanation:
# nlargest is a short form of sort then head.

# Expected Output:
#   name  score
# 1    B     91
# 3    D     88
# 2    C     78
