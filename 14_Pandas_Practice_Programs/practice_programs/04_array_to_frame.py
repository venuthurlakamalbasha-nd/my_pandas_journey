"""
Program 04: Table from a NumPy array

Topic: Pandas Practice Programs
Difficulty: Beginner

Problem Statement:
Turn a 3 by 2 array into a labeled table.

Logic:
Supply column names and row labels.
"""

import numpy as np
import pandas as pd

values = np.arange(1, 7).reshape(3, 2)
df = pd.DataFrame(values, columns=["x", "y"], index=["a", "b", "c"])
print(df)

# Explanation:
# Labels make the array easier to read.

# Expected Output:
#    x  y
# a  1  2
# b  3  4
# c  5  6
