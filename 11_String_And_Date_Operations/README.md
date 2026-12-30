# 11. String and Date Operations

## Definition
Tools for cleaning text (`.str`) and working with dates (`.dt`).

## Why do we use it?
Names, codes and dates often arrive as messy text.

## Where is it used?
Customer records, logs, sales trends and employee tenure.

## Simple explanation
Convert text to real dates with `pd.to_datetime()` first. **Resampling** groups a date index into periods such as months (`MS` = month start).

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| Case and spaces | Standardize text | `s.str.lower(), s.str.upper(), s.str.strip()` |
| Search | Test text | `s.str.contains('a'), s.str.startswith('A'), s.str.endswith('z')` |
| Change / split | Edit text | `s.str.replace('a', 'b'), s.str.split(' ', expand=True)` |
| len | Text length | `s.str.len()` |
| to_datetime | Text to date | `pd.to_datetime(s, format='%Y-%m-%d')` |
| Date parts | Year, month, day, weekday | `s.dt.year, s.dt.month, s.dt.day, s.dt.day_name()` |
| Differences | Time between dates | `(end - start).dt.days` |
| resample | Time-based grouping | `df.resample('MS', on='date').sum()` |

## Common mistakes

1. Using `.dt` on a column that is still text.
2. Mixing up day and month. Give an explicit `format`.
3. Using `str.contains` on missing values without `na=False`.

## Examples

### Example 1: String methods

Clean and test names and email addresses with .str methods.

```python
import pandas as pd

names = pd.Series(["  asha RAO ", "BEN das  "])
clean = names.str.strip().str.title()
print(clean.tolist())
print(clean.str.lower().tolist())
print(clean.str.upper().tolist())
print(clean.str.len().tolist())
print(clean.str.split(" ", expand=True))

emails = pd.Series(["asha@mail.com", "admin@shop.org"])
print(emails.str.contains("mail", regex=False).tolist())
print(emails.str.startswith("admin").tolist())
print(emails.str.endswith(".com").tolist())
print(emails.str.replace("@", " at ", regex=False).tolist())
```

**Output**

```text
['Asha Rao', 'Ben Das']
['asha rao', 'ben das']
['ASHA RAO', 'BEN DAS']
[8, 7]
      0    1
0  Asha  Rao
1   Ben  Das
[True, False]
[False, True]
[True, False]
['asha at mail.com', 'admin at shop.org']
```

File: [`examples/01_string_methods.py`](examples/01_string_methods.py)

### Example 2: Convert and extract dates

Convert text to dates, then get year, month, day and weekday.

```python
import pandas as pd

df = pd.DataFrame({"joined": ["2025-11-20", "2024-02-05", "2026-07-14"]})
df["joined"] = pd.to_datetime(df["joined"], format="%Y-%m-%d")

df["year"] = df["joined"].dt.year
df["month"] = df["joined"].dt.month
df["day"] = df["joined"].dt.day
df["weekday"] = df["joined"].dt.day_name()
print(df.sort_values("joined"))
```

**Output**

```text
      joined  year  month  day   weekday
1 2024-02-05  2024      2    5    Monday
0 2025-11-20  2025     11   20  Thursday
2 2026-07-14  2026      7   14   Tuesday
```

File: [`examples/02_date_parts.py`](examples/02_date_parts.py)

### Example 3: Date filtering, differences and resampling

Filter by date, count days and total sales by month.

```python
import pandas as pd

df = pd.DataFrame({
    "date": pd.to_datetime(["2026-02-10", "2026-01-05", "2026-01-25"]),
    "sales": [300, 100, 200],
}).sort_values("date")

print(df[df["date"].between("2026-01-10", "2026-02-28")])

# Fixed reference date keeps the output the same on every run
df["days_old"] = (pd.Timestamp("2026-03-01") - df["date"]).dt.days
print(df)

# MS means "month start"
print(df.resample("MS", on="date")["sales"].sum())
```

**Output**

```text
        date  sales
2 2026-01-25    200
0 2026-02-10    300
        date  sales  days_old
1 2026-01-05    100        55
2 2026-01-25    200        35
0 2026-02-10    300        19
date
2026-01-01    300
2026-02-01    300
Freq: MS, Name: sales, dtype: int64
```

File: [`examples/03_filter_difference_resample.py`](examples/03_filter_difference_resample.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Split email addresses](practice_programs/01_split_emails.py) (Beginner): Separate each email into user name and domain.
2. [Find late deliveries](practice_programs/02_delivery_delay.py) (Intermediate): Find orders that took more than 5 days to deliver.
