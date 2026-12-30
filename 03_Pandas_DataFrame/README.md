# 03. Pandas DataFrame

## Definition
A DataFrame is a two-dimensional labeled table with rows and columns.

## Why do we use it?
Real data is usually tabular, and each column can have its own data type.

## Where is it used?
Reports, database extracts, CSV files and machine learning feature tables.

## Simple explanation
Each row is one record and each column is one feature of that record.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| Create | From dictionary, list or array | `pd.DataFrame(data, columns=names)` |
| From CSV | Load a file | `pd.read_csv(path)` |
| Attributes | Table facts | `df.shape, df.size, df.ndim, df.columns, df.index, df.dtypes, df.values` |
| Select | One or many columns | `df['A'], df[['A', 'B']]` |
| Add / update | Assign a column | `df['C'] = df['A'] * 2` |
| Delete | Remove columns | `df.drop(columns=['C'])` |
| Rename | Change names | `df.rename(columns={'A': 'X'})` |
| Change type | Convert a column | `df['A'].astype('float')` |

## Common mistakes

1. Using single brackets for many columns: use `df[['A', 'B']]`.
2. Forgetting to save the result of `drop()` or `rename()`.
3. Passing lists of different lengths to `pd.DataFrame()`.

## Examples

### Example 1: Ways to create a DataFrame

Build DataFrames from a dictionary of lists, a list of records, a NumPy array and a CSV file.

```python
from pathlib import Path

import numpy as np
import pandas as pd

# Dictionary of lists: one list per column
by_column = pd.DataFrame({"ID": [1, 2], "City": ["Pune", "Agra"]})

# List of dictionaries: one dictionary per row
by_row = pd.DataFrame([{"ID": 3, "City": "Goa"}])

# NumPy array: supply the column names
from_array = pd.DataFrame(np.array([[1, 2], [3, 4]]), columns=["A", "B"])

# CSV file
path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
employees = pd.read_csv(path)

print(by_column)
print(by_row)
print(from_array)
print(employees[["Name", "Department"]].head(3))
```

**Output**

```text
   ID  City
0   1  Pune
1   2  Agra
   ID City
0   3  Goa
   A  B
0  1  2
1  3  4
     Name Department
0    Anil         IT
1  Bhavna         HR
2  Chetan    Finance
```

File: [`examples/01_create_dataframes.py`](examples/01_create_dataframes.py)

### Example 2: DataFrame attributes

Look at the size, labels, types and values of a table.

```python
import pandas as pd

df = pd.DataFrame(
    {"Product": ["Pen", "Bag"], "Price": [10, 450]},
    index=["p1", "p2"],
)

print("shape:", df.shape)
print("size:", df.size)
print("ndim:", df.ndim)
print("columns:", df.columns.tolist())
print("index:", df.index.tolist())
print(df.dtypes)
print(df.values)
# One row by label returns a Series
print(df.loc["p2"])
```

**Output**

```text
shape: (2, 2)
size: 4
ndim: 2
columns: ['Product', 'Price']
index: ['p1', 'p2']
Product      str
Price      int64
dtype: object
[['Pen' 10]
 ['Bag' 450]]
Product    Bag
Price      450
Name: p2, dtype: object
```

File: [`examples/02_attributes.py`](examples/02_attributes.py)

### Example 3: Working with columns

Select, add, update, rename, convert and delete columns.

```python
import pandas as pd

df = pd.DataFrame({"Item": ["Pen", "Bag"], "Price": [10, 450],
                   "Qty": [20, 2]})

# Select one column, then several
print(df["Item"])
print(df[["Item", "Price"]])

# Add a column
df["Total"] = df["Price"] * df["Qty"]

# Update a column (10% price increase for display)
df["Price"] = df["Price"] * 1.1

# Rename and change type
df = df.rename(columns={"Qty": "Quantity"})
df["Quantity"] = df["Quantity"].astype("float")

# Delete a column
df = df.drop(columns=["Total"])
print(df.round(2))
print(df.dtypes)
```

**Output**

```text
0    Pen
1    Bag
Name: Item, dtype: str
  Item  Price
0  Pen     10
1  Bag    450
  Item  Price  Quantity
0  Pen   11.0      20.0
1  Bag  495.0       2.0
Item            str
Price       float64
Quantity    float64
dtype: object
```

File: [`examples/03_column_operations.py`](examples/03_column_operations.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Calculate a bill](practice_programs/01_bill_table.py) (Beginner): Add an amount column to a bill and find the grand total.
2. [Add a Pass or Fail column](practice_programs/02_result_column.py) (Intermediate): Label each student using a pass mark of 40.
