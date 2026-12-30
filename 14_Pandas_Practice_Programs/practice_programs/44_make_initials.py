"""
Program 44: Create initials

Topic: Pandas Practice Programs
Difficulty: Intermediate

Problem Statement:
Make initials from full names.

Logic:
Split each name and join the first letters.
"""

import pandas as pd

names = pd.Series(["Sunil Kumar", "Mary Ann Joseph"])
print(names.map(lambda n: "".join(w[0] for w in n.split())).tolist())

# Explanation:
# A small function is clear for this task.

# Expected Output:
# ['SK', 'MAJ']
