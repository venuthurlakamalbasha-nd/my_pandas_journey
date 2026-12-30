"""
Program 01: Build a grocery price table

Topic: Pandas Introduction
Difficulty: Beginner

Problem Statement:
Create a table of three grocery items and their prices.

Logic:
Store each column in a dictionary and pass it to pd.DataFrame().
"""

import pandas as pd

# Step 1: Prepare the data
grocery = {"Item": ["Rice", "Milk", "Eggs"], "Price": [60, 30, 72]}

# Step 2: Build and display the table
df = pd.DataFrame(grocery)
print(df)

# Explanation:
# Dictionary keys become column names and the lists become column values.

# Expected Output:
#    Item  Price
# 0  Rice     60
# 1  Milk     30
# 2  Eggs     72
