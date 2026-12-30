# 01. Pandas Introduction

## Definition
Pandas is an open-source Python library for working with tables and labeled data.

## Why do we use it?
It loads, cleans, filters and summarizes data with very little code.

## Where is it used?
Data analysis, data science, finance, reporting and preparing machine learning data.

## Simple explanation
Think of Pandas as a spreadsheet that you control with Python. **Data analysis** means collecting data, cleaning it, exploring it and drawing conclusions.

**Features:** labeled data, missing-value handling, fast column math, grouping, merging, date tools and many file formats.

**Installing:** `pip install pandas`

**Pandas vs NumPy:** NumPy is best for numeric arrays of one type. Pandas adds row and column labels and allows a different type in each column.

**Series vs DataFrame:** a Series is one labeled column (1D). A DataFrame is a table of columns (2D).

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| Import | Load the library | `import pandas as pd` |
| Series | 1D labeled array | `pd.Series(data)` |
| DataFrame | 2D labeled table | `pd.DataFrame(data)` |
| Version | Installed version | `pd.__version__` |

## Common mistakes

1. Naming your own file `pandas.py`, which breaks the import.
2. Writing `pd.dataframe` instead of `pd.DataFrame`.
3. Forgetting `import pandas as pd`.

## Examples

### Example 1: Importing Pandas

Import Pandas and check that it works.

```python
import pandas as pd

# The alias "pd" is the standard short name for Pandas
major_version = pd.__version__.split(".")[0]
print("Pandas major version:", major_version)
```

**Output**

```text
Pandas major version: 3
```

File: [`examples/01_import_pandas.py`](examples/01_import_pandas.py)

### Example 2: Series and DataFrame

Compare a one-dimensional Series with a two-dimensional DataFrame.

```python
import pandas as pd

# A Series holds one column of values
marks = pd.Series([85, 90, 75], name="Marks")

# A DataFrame holds several columns
students = pd.DataFrame({"Name": ["Kamal", "Rahul", "Arun"], "Marks": marks})

print(marks)
print(students)
print("Dimensions:", marks.ndim, "and", students.ndim)
```

**Output**

```text
0    85
1    90
2    75
Name: Marks, dtype: int64
    Name  Marks
0  Kamal     85
1  Rahul     90
2   Arun     75
Dimensions: 1 and 2
```

File: [`examples/02_series_and_dataframe.py`](examples/02_series_and_dataframe.py)

### Example 3: NumPy vs Pandas

Show how Pandas adds labels on top of numeric arrays.

```python
import numpy as np
import pandas as pd

# NumPy arrays are accessed by position
array = np.array([250, 300, 150])
print("NumPy:", array[1])

# A Pandas Series can be accessed by a meaningful label
prices = pd.Series(array, index=["Pen", "Book", "Eraser"])
print("Pandas:", prices["Book"])
print(prices)
```

**Output**

```text
NumPy: 300
Pandas: 300
Pen       250
Book      300
Eraser    150
dtype: int64
```

File: [`examples/03_numpy_vs_pandas.py`](examples/03_numpy_vs_pandas.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Build a grocery price table](practice_programs/01_first_dataframe.py) (Beginner): Create a table of three grocery items and their prices.
2. [Take a Series out of a DataFrame](practice_programs/02_column_to_series.py) (Beginner): Extract one column from a table and confirm its type.
