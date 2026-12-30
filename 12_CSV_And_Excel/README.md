# 12. CSV and Excel

## Definition
Reading loads a file into a DataFrame. Writing saves a DataFrame to a file.

## Why do we use it?
CSV and Excel are the most common ways to exchange data.

## Where is it used?
Importing business data and exporting cleaned results.

## Simple explanation
A relative path starts from the folder where you run Python. These scripts build paths from `__file__`, so they work from any folder. Excel support needs `openpyxl`.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| read_csv | Load CSV | `pd.read_csv(path, usecols=[...], skiprows=1, na_values=['NA'])` |
| to_csv | Save CSV | `df.to_csv(path, index=False)` |
| read_excel | Load Excel | `pd.read_excel(path, sheet_name='Data')` |
| to_excel | Save Excel | `df.to_excel(path, index=False)` |
| ExcelWriter | Several sheets | `with pd.ExcelWriter(path) as writer:` |
| Paths | Portable file locations | `Path(__file__).parent / 'file.csv'` |

## Common mistakes

1. Saving the index by accident. Use `index=False`.
2. Hard-coding a path that exists only on your computer.
3. Losing leading zeros. Read codes with `dtype=str`.

## Examples

### Example 1: Read and write CSV

Load selected columns, export a cleaned file and read it again.

```python
from pathlib import Path

import pandas as pd

here = Path(__file__).resolve().parent
data = here.parents[1] / "datasets" / "students.csv"
out_dir = here / "output"
out_dir.mkdir(exist_ok=True)

df = pd.read_csv(data, usecols=["Student_ID", "Student_Name", "Marks"])
clean = df.drop_duplicates().dropna(subset=["Marks"])
clean.to_csv(out_dir / "clean_students.csv", index=False)

check = pd.read_csv(out_dir / "clean_students.csv")
print("Rows before and after:", len(df), len(check))
print(check.head(3))
```

**Output**

```text
Rows before and after: 17 15
  Student_ID Student_Name  Marks
0        S01        Aarav   88.0
1        S02         Diya   95.0
2        S03        Kabir   35.0
```

File: [`examples/01_read_write_csv.py`](examples/01_read_write_csv.py)

### Example 2: Skip rows and handle missing values

Read a messy file that has a title line and custom missing markers.

```python
from io import StringIO

import pandas as pd

# StringIO lets text behave like a file
text = StringIO("""Monthly stock report
code,item,stock
001,Pen,40
002,Bag,missing
003,Cup,-
""")

df = pd.read_csv(text, skiprows=1, na_values=["missing", "-"],
                 dtype={"code": str})
print(df)
print(df.isna().sum())
```

**Output**

```text
  code item  stock
0  001  Pen   40.0
1  002  Bag    NaN
2  003  Cup    NaN
code     0
item     0
stock    2
dtype: int64
```

File: [`examples/02_import_options.py`](examples/02_import_options.py)

### Example 3: Read and write Excel

Save two sheets to one workbook and read one back.

```python
from pathlib import Path

import pandas as pd

out_dir = Path(__file__).resolve().parent / "output"
out_dir.mkdir(exist_ok=True)
path = out_dir / "report.xlsx"

sales = pd.DataFrame({"item": ["Pen", "Bag"], "sales": [500, 900]})
stock = pd.DataFrame({"item": ["Pen", "Bag"], "stock": [20, 4]})

with pd.ExcelWriter(path) as writer:
    sales.to_excel(writer, sheet_name="Sales", index=False)
    stock.to_excel(writer, sheet_name="Stock", index=False)

print(pd.read_excel(path, sheet_name="Stock"))
print(pd.ExcelFile(path).sheet_names)
```

**Output**

```text
  item  stock
0  Pen     20
1  Bag      4
['Sales', 'Stock']
```

File: [`examples/03_read_write_excel.py`](examples/03_read_write_excel.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Read a semicolon file](practice_programs/01_semicolon_file.py) (Beginner): Load data that uses semicolons and decimal commas.
2. [Export one file per region](practice_programs/02_split_by_region.py) (Intermediate): Create a separate CSV file for every sales region.
