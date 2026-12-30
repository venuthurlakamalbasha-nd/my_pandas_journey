"""
Program 03: Table from tuples

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Create a book table from a list of tuples.

Logic:
Pass the list and name the columns.
"""

import pandas as pd

records = [("Emma", 1815), ("Dracula", 1897)]
books = pd.DataFrame(records, columns=["title", "year"])
print(books)

# Explanation:
# Each tuple becomes one row.

# Expected Output:
#      title  year
# 0     Emma  1815
# 1  Dracula  1897
