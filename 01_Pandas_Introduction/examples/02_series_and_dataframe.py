"""
Example 02: Series and DataFrame

Topic: Pandas Introduction

Purpose:
Compare a one-dimensional Series with a two-dimensional DataFrame.
"""

import pandas as pd

# A Series holds one column of values
marks = pd.Series([85, 90, 75], name="Marks")

# A DataFrame holds several columns
students = pd.DataFrame({"Name": ["Kamal", "Rahul", "Arun"], "Marks": marks})

print(marks)
print(students)
print("Dimensions:", marks.ndim, "and", students.ndim)

# Expected Output:
# 0    85
# 1    90
# 2    75
# Name: Marks, dtype: int64
#     Name  Marks
# 0  Kamal     85
# 1  Rahul     90
# 2   Arun     75
# Dimensions: 1 and 2
