"""
Program 01: Split email addresses

Topic: String and Date Operations
Difficulty: Beginner

Problem Statement:
Separate each email into user name and domain.

Logic:
Split at the @ sign and expand into two columns.
"""

import pandas as pd

emails = pd.Series(["neo@zion.com", "amy@lab.in"])
parts = emails.str.split("@", expand=True)
parts.columns = ["user", "domain"]
print(parts)

# Explanation:
# expand=True returns a DataFrame instead of lists.

# Expected Output:
#   user    domain
# 0  neo  zion.com
# 1  amy    lab.in
