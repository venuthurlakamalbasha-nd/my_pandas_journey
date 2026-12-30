"""
Program 01: Read a semicolon file

Topic: CSV and Excel
Difficulty: Beginner

Problem Statement:
Load data that uses semicolons and decimal commas.

Logic:
Set the sep and decimal options of read_csv.
"""

from io import StringIO

import pandas as pd

text = StringIO("item;price\nTea;2,50\nCoffee;3,75")
df = pd.read_csv(text, sep=";", decimal=",")
print(df)

# Explanation:
# Many European exports use this format.

# Expected Output:
#      item  price
# 0     Tea   2.50
# 1  Coffee   3.75
