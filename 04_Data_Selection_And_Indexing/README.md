# 04. Data Selection and Indexing

## Definition
Selection means picking the rows, columns or cells you need.

## Why do we use it?
Analysis usually works on a part of the data.

## Where is it used?
Finding customers, employees or orders that meet business rules.

## Simple explanation
`loc` uses labels and includes the end of a slice. `iloc` uses positions and excludes the end. `at` and `iat` read or write one cell.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| loc | Select by label | `df.loc[rows, cols]` |
| iloc | Select by position | `df.iloc[0:3, 0:2]` |
| at / iat | One cell | `df.at[label, col], df.iat[0, 1]` |
| Boolean indexing | Keep True rows | `df[df['A'] > 5]` |
| Multiple conditions | and / or / not | `df[(c1) & (c2)], df[c1 \| c2], df[~c1]` |
| isin | Match a list | `df['A'].isin([1, 2])` |
| between | Range, ends included | `df['A'].between(1, 5)` |
| query | Filter with text | `df.query('A > 5')` |
| Sort | Order the result | `df.sort_values('A')` |

## Common mistakes

1. Using `and` / `or` instead of `&` / `|`.
2. Leaving out parentheses around each condition.
3. Chained assignment `df[mask]['A'] = 1`. Use `df.loc[mask, 'A'] = 1`.

## Examples

### Example 1: loc, iloc, at and iat

Select rows, columns and single cells from employee data.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates().set_index("Employee_ID")

# Label slice includes E03
print(df.loc["E01":"E03", ["Name", "Salary"]])

# Position slice excludes position 2
print(df.iloc[0:2, 0:3])

# One cell by label and by position
print(df.at["E02", "Name"])
print(df.iat[0, 0])
```

**Output**

```text
               Name   Salary
Employee_ID                 
E01            Anil  65000.0
E02          Bhavna  52000.0
E03          Chetan  88000.0
               Name Department   Age
Employee_ID                         
E01            Anil         IT  29.0
E02          Bhavna         HR  34.0
Bhavna
Anil
```

File: [`examples/01_loc_iloc_at_iat.py`](examples/01_loc_iloc_at_iat.py)

### Example 2: Boolean filtering

Filter students with one or several conditions, isin and between.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "students.csv"
df = pd.read_csv(path).drop_duplicates()
cols = ["Student_Name", "Marks", "Attendance"]

# Single condition
print(df.loc[df["Marks"] > 85, cols])

# Both conditions must be True
print(df.loc[(df["Marks"] > 80) & (df["Attendance"] > 95), cols])

# Match any value from a list
print(df.loc[df["Student_Name"].isin(["Meera", "Arun"]), cols])

# Range including both ends
print(df.loc[df["Marks"].between(55, 65), cols])
```

**Output**

```text
   Student_Name  Marks  Attendance
0         Aarav   88.0        92.0
1          Diya   95.0        96.0
9          Sara   90.0        94.0
14         Arun   92.0        98.0
   Student_Name  Marks  Attendance
1          Diya   95.0        96.0
14         Arun   92.0        98.0
   Student_Name  Marks  Attendance
3         Meera   72.0        81.0
14         Arun   92.0        98.0
   Student_Name  Marks  Attendance
8         Arjun   58.0        77.0
12        Rahul   63.0        79.0
15        Kavya   55.0        70.0
```

File: [`examples/02_boolean_filtering.py`](examples/02_boolean_filtering.py)

### Example 3: query() and sorting

Filter with a readable expression and sort the result.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates()

min_salary = 60000
# @ refers to a Python variable
result = df.query("Department == 'IT' and Salary > @min_salary")

# Highest salary first
print(result[["Name", "Salary"]].sort_values("Salary", ascending=False))
```

**Output**

```text
    Name   Salary
5  Gauri  99000.0
9  Komal  82000.0
0   Anil  65000.0
```

File: [`examples/03_query_and_sort.py`](examples/03_query_and_sort.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Find students needing support](practice_programs/01_low_attendance_or_marks.py) (Intermediate): List students with marks below 40 or attendance below 70.
2. [Give a raise to one team](practice_programs/02_raise_salary.py) (Intermediate): Increase salaries in the HR department by 5 percent.
