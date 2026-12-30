"""
Example 03: Step 3: verify the answer

Topic: Pandas Practice Programs

Purpose:
Check that the result agrees with the input.
"""

import pandas as pd


df = pd.DataFrame({"fruit": ["fig", "date", "fig"], "money": [40, 90, 70]})
totals = df.groupby("fruit")["money"].sum()

# The group totals must add up to the overall total
assert totals.sum() == df["money"].sum()
print("Check passed:", totals.idxmax(), totals.max())

# Expected Output:
# Check passed: fig 110
