# 10. Merging and Combining Data

## Definition
Combining joins several tables into one.

## Why do we use it?
Related data is often stored in separate files or database tables.

## Where is it used?
Joining customers with orders, or stacking monthly files.

## Simple explanation
`concat` stacks tables. `merge` matches on columns. `join` matches on the index.

| Pandas | SQL | Keeps |
|---|---|---|
| how='inner' | INNER JOIN | matches only |
| how='left' | LEFT JOIN | all left rows |
| how='right' | RIGHT JOIN | all right rows |
| how='outer' | FULL OUTER JOIN | all rows |

Unlike SQL, Pandas also matches missing keys with each other.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| concat | Stack rows or columns | `pd.concat([a, b], axis=0)` |
| merge | SQL-style join | `a.merge(b, on='id', how='inner')` |
| Several keys | Match on many columns | `a.merge(b, on=['id', 'year'])` |
| join | Index-based | `a.join(b, how='left')` |
| suffixes | Same column names | `a.merge(b, on='id', suffixes=('_a', '_b'))` |
| validate / indicator | Check the result | `a.merge(b, validate='m:1', indicator=True)` |

## Common mistakes

1. Duplicate keys that silently multiply rows. Use `validate`.
2. Merging keys with different data types.
3. Using `concat` when rows must be matched by a key.

## Examples

### Example 1: Four types of merge

Compare inner, left, right and outer joins.

```python
import pandas as pd

customers = pd.DataFrame({"cid": [1, 2, 3], "name": ["Amy", "Bo", "Cy"]})
orders = pd.DataFrame({"cid": [1, 1, 4], "amount": [250, 100, 80]})

for how in ["inner", "left", "right", "outer"]:
    print(f"--- {how} ---")
    print(customers.merge(orders, on="cid", how=how))
```

**Output**

```text
--- inner ---
   cid name  amount
0    1  Amy     250
1    1  Amy     100
--- left ---
   cid name  amount
0    1  Amy   250.0
1    1  Amy   100.0
2    2   Bo     NaN
3    3   Cy     NaN
--- right ---
   cid name  amount
0    1  Amy     250
1    1  Amy     100
2    4  NaN      80
--- outer ---
   cid name  amount
0    1  Amy   250.0
1    1  Amy   100.0
2    2   Bo     NaN
3    3   Cy     NaN
4    4  NaN    80.0
```

File: [`examples/01_merge_types.py`](examples/01_merge_types.py)

### Example 2: concat() and join()

Stack tables and join them on their index.

```python
import pandas as pd

jan = pd.DataFrame({"item": ["pen"], "qty": [5]})
feb = pd.DataFrame({"item": ["bag"], "qty": [2]})

# Stack rows
print(pd.concat([jan, feb], ignore_index=True))

# Place side by side
print(pd.concat([jan, feb], axis=1))

# join matches on the index
price = pd.DataFrame({"price": [10, 500]}, index=["pen", "bag"])
stock = pd.DataFrame({"stock": [40]}, index=["pen"])
print(price.join(stock, how="left"))
```

**Output**

```text
  item  qty
0  pen    5
1  bag    2
  item  qty item  qty
0  pen    5  bag    2
     price  stock
pen     10   40.0
bag    500    NaN
```

File: [`examples/02_concat_and_join.py`](examples/02_concat_and_join.py)

### Example 3: Several keys and duplicate column names

Merge on two columns and control repeated names.

```python
import pandas as pd

target = pd.DataFrame({"region": ["N", "N"], "month": ["Jan", "Feb"],
                       "sales": [100, 120]})
actual = pd.DataFrame({"region": ["N", "N"], "month": ["Jan", "Feb"],
                       "sales": [90, 150]})

result = target.merge(actual, on=["region", "month"],
                      suffixes=("_target", "_actual"),
                      validate="one_to_one")
result["gap"] = result["sales_actual"] - result["sales_target"]
print(result)
```

**Output**

```text
  region month  sales_target  sales_actual  gap
0      N   Jan           100            90  -10
1      N   Feb           120           150   30
```

File: [`examples/03_keys_and_suffixes.py`](examples/03_keys_and_suffixes.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Find customers without orders](practice_programs/01_customers_without_orders.py) (Intermediate): List customers who have never ordered.
2. [Merge keys with different names](practice_programs/02_different_key_names.py) (Beginner): Attach department names when the key columns are named differently.
