# 07. Data Manipulation

## Definition
Manipulation means changing the content or layout of a table.

## Why do we use it?
Raw data rarely has the shape that analysis needs.

## Where is it used?
Updating records, preparing reports and reshaping inputs.

## Simple explanation
Most methods return a new DataFrame, so assign the result to a variable.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| Add rows | Append with concat | `pd.concat([df, new], ignore_index=True)` |
| Add columns | Assign or insert | `df.assign(C=1), df.insert(0, 'C', values)` |
| Update | Change matching rows | `df.loc[mask, 'A'] = value` |
| Delete | Rows or columns | `df.drop(index=[0]), df.drop(columns=['A'])` |
| rename / replace | Change names / values | `df.rename(columns={...})` |
| sort_values / sort_index | Order rows | `df.sort_values('A')` |
| set_index / reset_index | Move a column to / from the index | `df.set_index('ID')` |
| reindex | Conform to new labels | `df.reindex(labels, fill_value=0)` |

## Common mistakes

1. Calling `df.append()`, which no longer exists. Use `pd.concat()`.
2. Writing `df = df.sort_values(..., inplace=True)`, which makes `df` None.
3. Confusing `reindex` (choose labels) with `rename` (change labels).

## Examples

### Example 1: Add, update and delete

Change the rows and columns of a stock table.

```python
import pandas as pd

df = pd.DataFrame({"Item": ["Pen", "Bag"], "Stock": [50, 8]})

# Add a row
new_row = pd.DataFrame({"Item": ["Cup"], "Stock": [0]})
df = pd.concat([df, new_row], ignore_index=True)

# Add columns
df["Reorder"] = df["Stock"] < 10
df.insert(0, "Code", ["A1", "A2", "A3"])

# Update one record
df.loc[df["Item"] == "Bag", "Stock"] = 25
print(df)

# Delete a row and a column
df = df.drop(index=df[df["Stock"] == 0].index)
df = df.drop(columns="Reorder")
print(df)
```

**Output**

```text
  Code Item  Stock  Reorder
0   A1  Pen     50    False
1   A2  Bag     25     True
2   A3  Cup      0     True
  Code Item  Stock
0   A1  Pen     50
1   A2  Bag     25
```

File: [`examples/01_add_update_delete.py`](examples/01_add_update_delete.py)

### Example 2: Sorting and index handling

Use sort_values, sort_index, set_index, reset_index and reindex.

```python
import pandas as pd

df = pd.DataFrame({"ID": [103, 101, 102], "Score": [70, 95, 80]})

print(df.sort_values("Score", ascending=False))

indexed = df.set_index("ID").sort_index()
print(indexed)

# Ask for a label that does not exist yet
print(indexed.reindex([101, 102, 104], fill_value=0))

print(indexed.reset_index())
```

**Output**

```text
    ID  Score
1  101     95
2  102     80
0  103     70
     Score
ID        
101     95
102     80
103     70
     Score
ID        
101     95
102     80
104      0
    ID  Score
0  101     95
1  102     80
2  103     70
```

File: [`examples/02_sorting_and_index.py`](examples/02_sorting_and_index.py)

### Example 3: Rename, replace and select

Change column names and coded values, then pick records.

```python
import pandas as pd

df = pd.DataFrame({"nm": ["Lata", "Manu"], "g": ["F", "M"]})

df = df.rename(columns={"nm": "Name", "g": "Gender"})
df = df.replace({"Gender": {"F": "Female", "M": "Male"}})
df.columns = df.columns.str.lower()
print(df)
print(df[df["gender"] == "Female"])
```

**Output**

```text
   name  gender
0  Lata  Female
1  Manu    Male
   name  gender
0  Lata  Female
```

File: [`examples/03_rename_and_replace.py`](examples/03_rename_and_replace.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Rank players](practice_programs/01_rank_players.py) (Intermediate): Sort players by score and add a rank number.
2. [Fill missing dates](practice_programs/02_missing_days.py) (Intermediate): Show zero sales for days that have no record.
