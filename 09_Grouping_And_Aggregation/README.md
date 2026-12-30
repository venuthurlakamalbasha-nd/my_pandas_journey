# 09. Grouping and Aggregation

## Definition
Grouping splits rows by a key. Aggregation reduces each group to summary values.

## Why do we use it?
Business questions are often asked per department, product, month or customer.

## Where is it used?
Sales reports, HR summaries and customer analysis.

## Simple explanation
Remember **split, apply, combine**: split into groups, calculate for each, join the results.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| Single column | One key | `df.groupby('A')['B'].sum()` |
| Multiple columns | Several keys | `df.groupby(['A', 'C'])['B'].mean()` |
| agg | Many functions | `g['B'].agg(['sum', 'mean', 'count'])` |
| Named aggregation | Clear column names | `g.agg(total=('B', 'sum'))` |
| size / count | All rows / non-missing | `g.size(), g['B'].count()` |
| filter | Keep whole groups | `g.filter(lambda x: x['B'].sum() > 10)` |
| reset_index | Keys back to columns | `result.reset_index()` |

## Common mistakes

1. Averaging text columns. Select numeric columns first.
2. Mixing up `size()` and `count()`.
3. Forgetting that rows with a missing key are dropped by default.

## Examples

### Example 1: Department-wise summaries

Find employee count, total salary and average salary per department.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "employees.csv"
df = pd.read_csv(path).drop_duplicates()
df["Department"] = df["Department"].fillna("Unknown")

group = df.groupby("Department")
print(group.size())
print(group["Salary"].sum())
print(group["Salary"].mean().round(0))
# Several functions together
print(group["Salary"].agg(["count", "min", "max"]))
```

**Output**

```text
Department
Finance    3
HR         3
IT         5
Sales      4
Unknown    1
dtype: int64
Department
Finance    228000.0
HR         164000.0
IT         352000.0
Sales      178000.0
Unknown     54000.0
Name: Salary, dtype: float64
Department
Finance    76000.0
HR         54667.0
IT         70400.0
Sales      59333.0
Unknown    54000.0
Name: Salary, dtype: float64
            count      min      max
Department                         
Finance         3  61000.0  88000.0
HR              3  45000.0  67000.0
IT              5  48000.0  99000.0
Sales           3  50000.0  72000.0
Unknown         1  54000.0  54000.0
```

File: [`examples/01_department_summary.py`](examples/01_department_summary.py)

### Example 2: Product, month and region summaries

Use named aggregation, several grouping columns and monthly revenue.

```python
from pathlib import Path

import pandas as pd

path = Path(__file__).resolve().parents[2] / "datasets" / "sales.csv"
df = pd.read_csv(path, parse_dates=["Order_Date"]).drop_duplicates()
df["Sales"] = df["Sales"].fillna(df["Quantity"] * df["Price"])

# Product-wise sales with clear column names
products = df.groupby("Product").agg(
    orders=("Order_ID", "count"),
    revenue=("Sales", "sum"),
)
print(products)

# Monthly revenue
month = df["Order_Date"].dt.to_period("M")
print(df.groupby(month)["Sales"].sum())

# Two keys, then turn the keys back into columns
result = df.groupby(["Region", "Category"])["Sales"].sum().reset_index()
print(result.head(6))
```

**Output**

```text
          orders   revenue
Product                   
Chair          4  103500.0
Desk           3   63000.0
Keyboard       4   48000.0
Laptop         5  660000.0
Monitor        4  168000.0
Mouse          4   25000.0
Order_Date
2026-01    184000.0
2026-02     96500.0
2026-03     63500.0
2026-04    268500.0
2026-05    166000.0
2026-06    289000.0
Freq: M, Name: Sales, dtype: float64
  Region     Category     Sales
0   East  Accessories   13000.0
1   East  Electronics  158000.0
2   East    Furniture   18000.0
3  North  Accessories   23000.0
4  North  Electronics  201000.0
5  North    Furniture   41000.0
```

File: [`examples/02_named_and_multi_column.py`](examples/02_named_and_multi_column.py)

### Example 3: Filter groups and customer totals

Keep only the customers whose total purchases pass a limit.

```python
import pandas as pd

orders = pd.DataFrame({"Customer": ["Ravi", "Sana", "Ravi", "Tom", "Sana"],
                       "Amount": [500, 200, 700, 150, 100]})

totals = orders.groupby("Customer", as_index=False)["Amount"].sum()
print(totals)

# filter keeps every original row of a qualifying group
big = orders.groupby("Customer").filter(lambda g: g["Amount"].sum() > 250)
print(big)
```

**Output**

```text
  Customer  Amount
0     Ravi    1200
1     Sana     300
2      Tom     150
  Customer  Amount
0     Ravi     500
1     Sana     200
2     Ravi     700
4     Sana     100
```

File: [`examples/03_filter_groups.py`](examples/03_filter_groups.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Find the best region](practice_programs/01_best_region.py) (Intermediate): Which region earned the highest recorded sales?
2. [Top earner in each department](practice_programs/02_top_earner_each_team.py) (Intermediate): Show the highest-paid employee of every department.
