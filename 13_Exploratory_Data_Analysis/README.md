# 13. Exploratory Data Analysis

## Definition
EDA is the process of examining data to understand it and find patterns.

## Why do we use it?
It guides cleaning, shows relationships and prevents wrong conclusions.

## Where is it used?
Before dashboards, statistical work and machine learning.

## Simple explanation
Check structure, then missing values and duplicates, then each numeric and category column, then relationships. **Correlation** ranges from -1 to 1. It measures straight-line association and does not prove cause.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| Structure | Size and types | `df.shape, df.dtypes` |
| Numeric | Statistics | `df.describe()` |
| Categorical | Frequencies | `df['A'].value_counts(normalize=True)` |
| Missing / duplicates | Quality checks | `df.isna().sum(), df.duplicated().sum()` |
| Correlation | Association | `df.corr(numeric_only=True)` |
| Outliers | IQR rule | `s.quantile(0.25), s.quantile(0.75)` |
| Visual prep | Chart-ready table | `df.pivot_table(index='A', columns='B', values='C')` |

## Common mistakes

1. Calculating statistics before removing duplicates.
2. Reading correlation as cause.
3. Drawing big conclusions from a very small sample.

## Examples

### Example 1: Structure, missing values and duplicates

Run the first quality checks of an EDA.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path)

print("Shape:", df.shape)
print(df.dtypes)
print("Missing:")
print(df.isna().sum())
print("Missing percent:")
print(df.isna().mean().mul(100).round(1))
print("Duplicate rows:", df.duplicated().sum())
```

**Output**

```text
Shape: (17, 8)
Employee_ID         str
Name                str
Department          str
Age             float64
Gender              str
Salary          float64
Joining_Date        str
Experience      float64
dtype: object
Missing:
Employee_ID     0
Name            0
Department      1
Age             1
Gender          0
Salary          1
Joining_Date    0
Experience      1
dtype: int64
Missing percent:
Employee_ID     0.0
Name            0.0
Department      5.9
Age             5.9
Gender          0.0
Salary          5.9
Joining_Date    0.0
Experience      5.9
dtype: float64
Duplicate rows: 1
```

File: [`examples/01_structure_and_quality.py`](examples/01_structure_and_quality.py)

### Example 2: Numeric and categorical analysis

Summarize numbers, categories, correlation and outliers.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates()

print(df[["Age", "Salary", "Experience"]].describe().round(1))
print(df["Department"].value_counts(normalize=True).round(2))
print(df[["Age", "Salary", "Experience"]].corr().round(2))

q1, q3 = df["Salary"].quantile([0.25, 0.75])
upper = q3 + 1.5 * (q3 - q1)
lower = q1 - 1.5 * (q3 - q1)
outliers = df[(df["Salary"] < lower) | (df["Salary"] > upper)]
print("Salary outliers:", len(outliers))
```

**Output**

```text
        Age   Salary  Experience
count  15.0     15.0        15.0
mean   32.7  65066.7         8.5
std     6.1  15975.3         5.5
min    24.0  45000.0         1.0
25%    28.5  53000.0         4.5
50%    31.0  61000.0         7.0
75%    37.0  75500.0        12.5
max    45.0  99000.0        20.0
Department
IT         0.33
Sales      0.27
HR         0.20
Finance    0.20
Name: proportion, dtype: float64
             Age  Salary  Experience
Age         1.00    0.67        1.00
Salary      0.67    1.00        0.71
Experience  1.00    0.71        1.00
Salary outliers: 0
```

File: [`examples/02_numbers_and_categories.py`](examples/02_numbers_and_categories.py)

### Example 3: Find patterns and prepare chart data

Build summary tables that are ready for plotting.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path, parse_dates=["Order_Date"]).drop_duplicates()
df["Sales"] = df["Sales"].fillna(df["Quantity"] * df["Price"])
df["Month"] = df["Order_Date"].dt.strftime("%Y-%m")

# One row per month and one column per category
table = df.pivot_table(index="Month", columns="Category", values="Sales",
                       aggfunc="sum", fill_value=0)
print(table)
```

**Output**

```text
Category  Accessories  Electronics  Furniture
Month                                        
2026-01        5000.0     158000.0    21000.0
2026-02       14500.0      55000.0    27000.0
2026-03        7500.0      24000.0    32000.0
2026-04        7500.0     225000.0    36000.0
2026-05       28000.0     110000.0    28000.0
2026-06       10500.0     256000.0    22500.0
```

File: [`examples/03_patterns_for_charts.py`](examples/03_patterns_for_charts.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Compare mean and median](practice_programs/01_skew_check.py) (Beginner): Check whether a few large bills pull the average upward.
2. [Find the strongest relationship](practice_programs/02_strongest_correlation.py) (Intermediate): Which column is most related to exam score?
