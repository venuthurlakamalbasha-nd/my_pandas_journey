"""
Example 03: NumPy vs Pandas

Topic: Pandas Introduction

Purpose:
Show how Pandas adds labels on top of numeric arrays.
"""

import numpy as np
import pandas as pd

# NumPy arrays are accessed by position
array = np.array([250, 300, 150])
print("NumPy:", array[1])

# A Pandas Series can be accessed by a meaningful label
prices = pd.Series(array, index=["Pen", "Book", "Eraser"])
print("Pandas:", prices["Book"])
print(prices)

# Expected Output:
# NumPy: 300
# Pandas: 300
# Pen       250
# Book      300
# Eraser    150
# dtype: int64
