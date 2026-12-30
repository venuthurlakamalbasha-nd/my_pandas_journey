# 05. Data Inspection

## Definition
Inspection is the first look at a dataset's size, types and content.

## Why do we use it?
It reveals problems before they spoil your results.

## Where is it used?
At the start of every analysis project.

## Simple explanation
An analyst opening an unfamiliar file usually asks: How big is it (`shape`)? What do rows look like (`head`, `sample`)? Are types right (`dtypes`, `info`)? What is missing or repeated? What are the typical values (`describe`, `value_counts`)?

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| head / tail / sample | See rows | `df.head(), df.tail(), df.sample(3, random_state=1)` |
| info | Types and non-null counts | `df.info()` |
| describe | Summary statistics | `df.describe(include='all')` |
| shape / columns / dtypes / index | Structure | `df.shape` |
| memory_usage | Bytes per column | `df.memory_usage(deep=True)` |
| value_counts | Category frequency | `df['A'].value_counts()` |
| unique / nunique | Distinct values | `df['A'].unique(), df.nunique()` |

## Common mistakes

1. Skipping inspection and analyzing right away.
2. Writing `print(df.info())`, which also prints `None`.
3. Trusting `describe()` for numbers that are stored as text.

## Examples

### Example 1: First look at a dataset

Check rows, size and column names of an unfamiliar file.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path)

print("Shape:", df.shape)
print(df.columns.tolist())
print(df.index)
print(df[["Order_ID", "Product", "Sales"]].head(3))
print(df[["Order_ID", "Product", "Sales"]].tail(3))
# random_state gives the same sample on every run
print(df[["Order_ID", "Product"]].sample(3, random_state=42))
```

**Output**

```text
Shape: (25, 8)
['Order_ID', 'Product', 'Category', 'Quantity', 'Price', 'Sales', 'Order_Date', 'Region']
RangeIndex(start=0, stop=25, step=1)
   Order_ID Product     Sales
0      1001  Laptop  110000.0
1      1002   Mouse    5000.0
2      1003    Desk   21000.0
    Order_ID   Product    Sales
22      1023     Chair  22500.0
23      1024  Keyboard  10500.0
24      1005  Keyboard  12000.0
    Order_ID  Product
8       1009  Monitor
16      1017   Laptop
0       1001   Laptop
```

File: [`examples/01_first_look.py`](examples/01_first_look.py)

### Example 2: Types, statistics and memory

Check data types, missing counts, statistics and memory use.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path)

df.info(memory_usage=False)
print(df.dtypes)
print(df[["Quantity", "Price", "Sales"]].describe().round(1))
print(df[["Quantity", "Price"]].memory_usage(index=False))
```

**Output**

```text
<class 'pandas.DataFrame'>
RangeIndex: 25 entries, 0 to 24
Data columns (total 8 columns):
 #   Column      Non-Null Count  Dtype  
---  ------      --------------  -----  
 0   Order_ID    25 non-null     int64  
 1   Product     25 non-null     str    
 2   Category    25 non-null     str    
 3   Quantity    24 non-null     float64
 4   Price       24 non-null     float64
 5   Sales       24 non-null     float64
 6   Order_Date  25 non-null     str    
 7   Region      25 non-null     str    
dtypes: float64(3), int64(1), str(4)Order_ID        int64
Product           str
Category          str
Quantity      float64
Price         float64
Sales         float64
Order_Date        str
Region            str
dtype: object
       Quantity    Price     Sales
count      24.0     24.0      24.0
mean        6.0  15291.7   43979.2
std         4.6  21171.1   54721.5
min         1.0    500.0    2500.0
25%         3.0   1500.0   11625.0
50%         4.5   5750.0   21750.0
75%         8.0  12000.0   49750.0
max        20.0  55000.0  220000.0
Quantity    200
Price       200
dtype: int64
```

File: [`examples/02_types_and_statistics.py`](examples/02_types_and_statistics.py)

### Example 3: Inspect categories

Count and list the values of category columns.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path)

print(df["Category"].unique().tolist())
print(df[["Product", "Category", "Region"]].nunique())
print(df["Region"].value_counts())
```

**Output**

```text
['Electronics', 'Accessories', 'Furniture']
Product     6
Category    3
Region      4
dtype: int64
Region
South    8
North    6
West     6
East     5
Name: count, dtype: int64
```

File: [`examples/03_category_check.py`](examples/03_category_check.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Write a quality report function](practice_programs/01_inspection_report.py) (Intermediate): Summarize type, missing count and distinct count for every column.
2. [Separate numeric and text columns](practice_programs/02_numeric_and_text_columns.py) (Beginner): List which columns are numeric and which are not.
