"""
Example 01: String methods

Topic: String and Date Operations

Purpose:
Clean and test names and email addresses with .str methods.
"""

import pandas as pd

names = pd.Series(["  asha RAO ", "BEN das  "])
clean = names.str.strip().str.title()
print(clean.tolist())
print(clean.str.lower().tolist())
print(clean.str.upper().tolist())
print(clean.str.len().tolist())
print(clean.str.split(" ", expand=True))

emails = pd.Series(["asha@mail.com", "admin@shop.org"])
print(emails.str.contains("mail", regex=False).tolist())
print(emails.str.startswith("admin").tolist())
print(emails.str.endswith(".com").tolist())
print(emails.str.replace("@", " at ", regex=False).tolist())

# Expected Output:
# ['Asha Rao', 'Ben Das']
# ['asha rao', 'ben das']
# ['ASHA RAO', 'BEN DAS']
# [8, 7]
#       0    1
# 0  Asha  Rao
# 1   Ben  Das
# [True, False]
# [False, True]
# [True, False]
# ['asha at mail.com', 'admin at shop.org']
