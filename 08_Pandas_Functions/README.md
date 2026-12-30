# 08. Pandas Functions

## Definition
Built-in methods that calculate or transform values.

## Why do we use it?
They are shorter and usually faster than Python loops.

## Where is it used?
KPIs, feature creation and summaries.

## Simple explanation
`map` works value by value on a Series. `apply` passes a whole column or row of a DataFrame to a function. `agg` reduces to summaries. `transform` returns a result with the original length. `groupby` splits data into groups.

**Version note:** `DataFrame.map()` was added in pandas 2.1. It replaces `DataFrame.applymap()`, which is removed in pandas 3.0.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| Totals and centre | Summaries | `s.sum(), s.mean(), s.median(), s.mode()` |
| Range and spread | Limits and variation | `s.min(), s.max(), s.std(), s.var()` |
| count | Non-missing values | `s.count()` |
| describe | Many statistics | `s.describe()` |
| round / abs | Round / remove sign | `s.round(2), s.abs()` |
| map / apply | Custom logic | `s.map(func), df.apply(func, axis=1)` |
| DataFrame.map | Every cell | `df.map(func)` |
| agg / transform | Reduce / keep shape | `s.agg(['min', 'max'])` |
| groupby | Per-group results | `df.groupby('A')['B'].sum()` |

## Common mistakes

1. Using `apply` where simple column math works.
2. Expecting `count()` to include missing values.
3. Forgetting that `mode()` returns a Series.

## Examples

### Example 1: Math and statistics methods

Use sum, mean, median, mode, min, max, count, std, var, describe, round and abs.

```python
import pandas as pd

profit = pd.Series([120, -40, 200, 120, None], name="Profit")

print("sum:", profit.sum())
print("mean:", profit.mean())
print("median:", profit.median())
print("mode:", profit.mode().tolist())
print("min/max:", profit.min(), profit.max())
# count ignores the missing value
print("count:", profit.count())
# std and var use the sample formula (ddof=1)
print("std:", round(profit.std(), 2))
print("var:", round(profit.var(), 2))
print(profit.describe().round(2))
print((profit / 3).round(1).tolist())
print(profit.abs().tolist())
```

**Output**

```text
sum: 400.0
mean: 100.0
median: 120.0
mode: [120.0]
min/max: -40.0 200.0
count: 4
std: 100.66
var: 10133.33
count      4.00
mean     100.00
std      100.66
min      -40.00
25%       80.00
50%      120.00
75%      140.00
max      200.00
Name: Profit, dtype: float64
[40.0, -13.3, 66.7, 40.0, nan]
[120.0, 40.0, 200.0, 120.0, nan]
```

File: [`examples/01_math_and_statistics.py`](examples/01_math_and_statistics.py)

### Example 2: apply() and map()

Run custom logic on values, rows and whole tables.

```python
import pandas as pd

df = pd.DataFrame({"maths": [80, 35], "science": [70, 55]})

# Series.map: one value at a time
print(df["maths"].map(lambda m: "Pass" if m >= 40 else "Fail"))

# DataFrame.apply: axis=1 passes one row at a time
print(df.apply(lambda row: row.max() - row.min(), axis=1))


def add_percent(value):
    """Return the value as percentage text."""
    return f"{value}%"


# Version-aware element-wise operation
if hasattr(pd.DataFrame, "map"):
    print(df.map(add_percent))  # pandas 2.1 and later
else:
    print(df.applymap(add_percent))  # older pandas
```

**Output**

```text
0    Pass
1    Fail
Name: maths, dtype: str
0    10
1    20
dtype: int64
  maths science
0   80%     70%
1   35%     55%
```

File: [`examples/02_apply_and_map.py`](examples/02_apply_and_map.py)

### Example 3: agg(), transform() and groupby()

Compare reducing values with keeping the original shape.

```python
import pandas as pd

df = pd.DataFrame({"Team": ["X", "X", "Y"], "Points": [10, 20, 40]})

# agg returns summaries
print(df["Points"].agg(["min", "max", "mean"]).round(2))

# groupby returns one result per group
print(df.groupby("Team")["Points"].sum())

# transform returns one result per original row
df["TeamTotal"] = df.groupby("Team")["Points"].transform("sum")
df["Share"] = (df["Points"] / df["TeamTotal"]).round(2)
print(df)
```

**Output**

```text
min     10.00
max     40.00
mean    23.33
Name: Points, dtype: float64
Team
X    30
Y    40
Name: Points, dtype: int64
  Team  Points  TeamTotal  Share
0    X      10         30   0.33
1    X      20         30   0.67
2    Y      40         40   1.00
```

File: [`examples/03_agg_transform_groupby.py`](examples/03_agg_transform_groupby.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Create salary bands](practice_programs/01_salary_bands.py) (Beginner): Label salaries as Low, Mid or High.
2. [Measure forecast error](practice_programs/02_forecast_error.py) (Intermediate): Find the mean absolute error of a sales forecast.
