# 06. Data Cleaning

## Definition
Data cleaning means fixing or removing missing, wrong, repeated or inconsistent data.

## Why do we use it?
Poor data gives wrong answers.

## Where is it used?
Before reporting, dashboards and model training.

## Simple explanation
Find the problem, decide what it means, fix it, then check again. An **outlier** is a value far from the rest. The IQR rule flags values below Q1 - 1.5 IQR or above Q3 + 1.5 IQR. Flag them and investigate before removing.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| isnull / isna | True where missing | `df.isna().sum()` |
| notnull / notna | True where present | `df['A'].notna()` |
| dropna | Remove missing | `df.dropna(subset=['A'])` |
| fillna | Fill missing | `df['A'].fillna(value)` |
| replace | Swap values | `df.replace({'old': 'new'})` |
| duplicated | Mark repeats | `df.duplicated()` |
| drop_duplicates | Remove repeats | `df.drop_duplicates()` |
| rename | Fix column names | `df.rename(columns={...})` |
| astype / to_numeric | Fix types | `pd.to_numeric(s, errors='coerce')` |
| String cleaning | Fix text | `s.str.strip().str.title()` |

## Common mistakes

1. Filling every missing value with 0.
2. Comparing with `== None` or `== np.nan`. Use `isna()`.
3. Removing outliers without checking whether they are real.

## Examples

### Example 1: Detect, drop and fill missing values

Practise isnull, isna, notnull, notna, dropna and fillna.

```python
import numpy as np
import pandas as pd

df = pd.DataFrame({"Name": ["Ali", "Bina", "Carl"],
                   "Age": [25, np.nan, 31],
                   "City": ["Surat", "Kochi", None]})

# isnull() is another name for isna()
print(df.isna().sum())
print(df.isnull().equals(df.isna()))

# notnull() is another name for notna()
print(df.loc[df["Age"].notna(), "Name"].tolist())
print(df["City"].notnull().tolist())

# Option 1: remove rows with any missing value
print(df.dropna())

# Option 2: fill each column with a suitable value
filled = df.fillna({"Age": df["Age"].median(), "City": "Unknown"})
print(filled)
```

**Output**

```text
Name    0
Age     1
City    1
dtype: int64
True
['Ali', 'Carl']
[True, True, False]
  Name   Age   City
0  Ali  25.0  Surat
   Name   Age     City
0   Ali  25.0    Surat
1  Bina  28.0    Kochi
2  Carl  31.0  Unknown
```

File: [`examples/01_missing_values.py`](examples/01_missing_values.py)

### Example 2: Duplicates, replace and data types

Remove repeated rows and convert messy text into numbers.

```python
import pandas as pd

raw = pd.DataFrame({"ord id": [1, 2, 2, 3],
                    "amt": ["100", "250", "250", "not available"],
                    "paid": ["Y", "N", "N", "Y"]})

print(raw.duplicated().tolist())
df = raw.drop_duplicates().reset_index(drop=True)

# Clear column names
df = df.rename(columns={"ord id": "order_id", "amt": "amount"})

# Invalid text becomes NaN
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
df["paid"] = df["paid"].replace({"Y": "Yes", "N": "No"})
df["order_id"] = df["order_id"].astype("str")
print(df)
print(df.dtypes)
```

**Output**

```text
[False, False, True, False]
  order_id  amount paid
0        1   100.0  Yes
1        2   250.0   No
2        3     NaN  Yes
order_id        str
amount      float64
paid            str
dtype: object
```

File: [`examples/02_duplicates_and_types.py`](examples/02_duplicates_and_types.py)

### Example 3: Inconsistent text and outliers

Standardize text and flag unusual values with the IQR rule.

```python
import pandas as pd

df = pd.DataFrame({
    "City": [" mumbai", "Mumbai ", "MUMBAI", "Delhi", "delhi "],
    "Bill": [200, 220, 210, 230, 5000],
})

# Trim spaces and use one letter case
df["City"] = df["City"].str.strip().str.title()

q1 = df["Bill"].quantile(0.25)
q3 = df["Bill"].quantile(0.75)
iqr = q3 - q1
# Flag, do not delete, so that someone can check the value
df["Outlier"] = ~df["Bill"].between(q1 - 1.5 * iqr, q3 + 1.5 * iqr)
print(df)
```

**Output**

```text
     City  Bill  Outlier
0  Mumbai   200    False
1  Mumbai   220    False
2  Mumbai   210    False
3   Delhi   230    False
4   Delhi  5000     True
```

File: [`examples/03_text_and_outliers.py`](examples/03_text_and_outliers.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Fill missing salary by department](practice_programs/01_fill_by_group.py) (Intermediate): Replace a missing salary with the median of that department.
2. [Clean phone numbers](practice_programs/02_clean_phone_numbers.py) (Intermediate): Remove symbols from phone numbers and keep only 10-digit values.
