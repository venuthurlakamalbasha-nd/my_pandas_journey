"""
Example 02: Sorting and index handling

Topic: Data Manipulation

Purpose:
Use sort_values, sort_index, set_index, reset_index and reindex.
"""

import pandas as pd

df = pd.DataFrame({"ID": [103, 101, 102], "Score": [70, 95, 80]})

print(df.sort_values("Score", ascending=False))

indexed = df.set_index("ID").sort_index()
print(indexed)

# Ask for a label that does not exist yet
print(indexed.reindex([101, 102, 104], fill_value=0))

print(indexed.reset_index())

# Expected Output:
#     ID  Score
# 1  101     95
# 2  102     80
# 0  103     70
#      Score
# ID
# 101     95
# 102     80
# 103     70
#      Score
# ID
# 101     95
# 102     80
# 104      0
#     ID  Score
# 0  101     95
# 1  102     80
# 2  103     70
