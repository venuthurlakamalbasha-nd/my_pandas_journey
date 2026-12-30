"""
Program 02: Measure forecast error

Topic: Pandas Functions
Difficulty: Intermediate

Problem Statement:
Find the mean absolute error of a sales forecast.

Logic:
Subtract forecast from actual, remove the sign, then average.
"""

import pandas as pd

df = pd.DataFrame({"actual": [100, 150, 200], "forecast": [110, 140, 230]})
error = (df["actual"] - df["forecast"]).abs()
print("Mean absolute error:", round(error.mean(), 2))

# Explanation:
# This measure is widely used to evaluate machine learning predictions.

# Expected Output:
# Mean absolute error: 16.67
