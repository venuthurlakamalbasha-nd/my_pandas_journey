"""
Example 01: Importing Pandas

Topic: Pandas Introduction

Purpose:
Import Pandas and check that it works.
"""

import pandas as pd

# The alias "pd" is the standard short name for Pandas
major_version = pd.__version__.split(".")[0]
print("Pandas major version:", major_version)

# Expected Output:
# Pandas major version: 3
