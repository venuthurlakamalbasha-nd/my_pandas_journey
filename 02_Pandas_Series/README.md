# 02. Pandas Series

## Definition
A Series is a one-dimensional array in which every value has a label (index).

## Why do we use it?
It stores one variable, such as marks or prices, and supports fast calculations.

## Where is it used?
Every DataFrame column is a Series.

## Simple explanation
A Series works like a mix of a list and a dictionary: you can use a position or a label.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| Create | From list or dictionary | `pd.Series(data, index=labels)` |
| Access | By label or position | `s.loc['a'], s.iloc[0]` |
| Update | Change a value | `s.loc['a'] = 10` |
| Attributes | Facts about a Series | `s.index, s.values, s.dtype, s.shape, s.name` |
| head / tail | First or last values | `s.head(n), s.tail(n)` |
| info / describe | Structure / statistics | `s.info(), s.describe()` |
| unique / nunique | Distinct values / their count | `s.unique(), s.nunique()` |
| value_counts | Frequency of each value | `s.value_counts()` |

## Common mistakes

1. Using `s[0]` for a position when labels are text. Use `s.iloc[0]`.
2. Expecting math to match by position. Pandas matches by index label.
3. Writing `s.shape()`. Attributes have no parentheses.

## Examples

### Example 1: Creating Series

Create a Series from a list, a dictionary and with custom labels.

```python
import pandas as pd

# From a list: the index starts at 0
from_list = pd.Series([10, 20, 30])

# From a dictionary: keys become the index
from_dict = pd.Series({"Jan": 500, "Feb": 650})

# With a custom index
custom = pd.Series([88, 92], index=["Asha", "Ben"], name="Marks")

print(from_list)
print(from_dict)
print(custom)
```

**Output**

```text
0    10
1    20
2    30
dtype: int64
Jan    500
Feb    650
dtype: int64
Asha    88
Ben     92
Name: Marks, dtype: int64
```

File: [`examples/01_create_series.py`](examples/01_create_series.py)

### Example 2: Access, update and operate

Read, change and calculate with Series values, and view attributes.

```python
import pandas as pd

prices = pd.Series([100, 250, 80], index=["pen", "bag", "cup"])

# Access by label and by position
print(prices.loc["bag"], prices.iloc[0])

# Update one value
prices.loc["cup"] = 90

# Operations apply to every value
print(prices * 2)
print(prices[prices > 95])

# Attributes describe the Series
print(prices.index.tolist())
print(prices.values)
print(prices.dtype, prices.shape, prices.size)
```

**Output**

```text
250 100
pen    200
bag    500
cup    180
dtype: int64
pen    100
bag    250
dtype: int64
['pen', 'bag', 'cup']
[100 250  90]
int64 (3,) 3
```

File: [`examples/02_access_and_update.py`](examples/02_access_and_update.py)

### Example 3: Series methods

Inspect repeated values using common Series methods.

```python
import pandas as pd

cities = pd.Series(["Pune", "Delhi", "Pune", "Goa", "Pune", "Delhi"])

print(cities.head(2))
print(cities.tail(2))
print(cities.unique().tolist())
print("Distinct cities:", cities.nunique())
print(cities.value_counts())
print(cities.describe())
# info() prints its own report, so do not wrap it in print()
cities.info(memory_usage=False)
```

**Output**

```text
0     Pune
1    Delhi
dtype: str
4     Pune
5    Delhi
dtype: str
['Pune', 'Delhi', 'Goa']
Distinct cities: 3
Pune     3
Delhi    2
Goa      1
Name: count, dtype: int64
count        6
unique       3
top       Pune
freq         3
dtype: object
<class 'pandas.Series'>
RangeIndex: 6 entries, 0 to 5
Series name: None
Non-Null Count  Dtype
--------------  -----
6 non-null      str  
dtypes: str(1)
```

File: [`examples/03_series_methods.py`](examples/03_series_methods.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Find hot days](practice_programs/01_temperature_series.py) (Beginner): From a week of temperatures, show the days above 30 degrees.
2. [Add two stock lists](practice_programs/02_align_stock.py) (Intermediate): Combine stock from two shops when some products differ.
