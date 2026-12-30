# 14. Pandas Practice Programs

## Definition
A set of 50 numbered problems that combine the earlier topics.

## Why do we use it?
Regular practice builds speed and confidence.

## Where is it used?
Revision and interview preparation.

## Simple explanation
Read the problem, write your own solution, then compare. Each file has the problem, logic, difficulty, code, explanation and expected output. The examples folder shows a three-step method for solving any problem.

## Concepts and syntax

| Concept | Meaning | Syntax |
|---|---|---|
| Understand | Know the input and required output | `df.head()` |
| Plan | Write the steps as comments | `# filter, group, sort` |
| Verify | Check the result on a small case | `assert total == 60` |

## Common mistakes

1. Reading the solution before trying.
2. Writing everything in one long line.
3. Not checking the result.

## Examples

### Example 1: Step 1: understand the data

Look at the data before writing any solution.

```python
import pandas as pd


# Question: which fruit earned the most money?
df = pd.DataFrame({"fruit": ["fig", "date", "fig"], "money": [40, 90, 70]})
print(df.head())
print(df.dtypes)
```

**Output**

```text
  fruit  money
0   fig     40
1  date     90
2   fig     70
fruit      str
money    int64
dtype: object
```

File: [`examples/01_step_understand.py`](examples/01_step_understand.py)

### Example 2: Step 2: plan in comments

Turn the question into small steps, then code them.

```python
import pandas as pd


df = pd.DataFrame({"fruit": ["fig", "date", "fig"], "money": [40, 90, 70]})

# 1. Group by fruit
# 2. Add up money
# 3. Sort from high to low
totals = df.groupby("fruit")["money"].sum().sort_values(ascending=False)
print(totals)
```

**Output**

```text
fruit
fig     110
date     90
Name: money, dtype: int64
```

File: [`examples/02_step_plan.py`](examples/02_step_plan.py)

### Example 3: Step 3: verify the answer

Check that the result agrees with the input.

```python
import pandas as pd


df = pd.DataFrame({"fruit": ["fig", "date", "fig"], "money": [40, 90, 70]})
totals = df.groupby("fruit")["money"].sum()

# The group totals must add up to the overall total
assert totals.sum() == df["money"].sum()
print("Check passed:", totals.idxmax(), totals.max())
```

**Output**

```text
Check passed: fig 110
```

File: [`examples/03_step_verify.py`](examples/03_step_verify.py)

## Practice programs

Try each problem yourself before opening the solution.

1. [Series of squares](practice_programs/01_series_squares.py) (Beginner): Create a Series holding the squares of 1 to 5.
2. [Look up a capital](practice_programs/02_dict_lookup.py) (Beginner): Find the capital of a country from a Series.
3. [Table from tuples](practice_programs/03_records_to_frame.py) (Beginner): Create a book table from a list of tuples.
4. [Table from a NumPy array](practice_programs/04_array_to_frame.py) (Beginner): Turn a 3 by 2 array into a labeled table.
5. [Select columns by name pattern](practice_programs/05_select_by_type.py) (Intermediate): Select every column whose name starts with score_.
6. [Select the last two rows](practice_programs/06_last_rows.py) (Beginner): Show the two most recent log entries.
7. [Exclude cancelled orders](practice_programs/07_exclude_values.py) (Beginner): Keep orders whose status is not Cancelled or Returned.
8. [Price range with query](practice_programs/08_query_range.py) (Beginner): Find phones priced from 10000 to 20000.
9. [Sort by two columns](practice_programs/09_sort_two_keys.py) (Beginner): Sort by class ascending and marks descending.
10. [Top three scores](practice_programs/10_top_three.py) (Beginner): Show the three highest scores.
11. [Count all missing cells](practice_programs/11_count_nulls.py) (Beginner): Count missing cells in the whole table.
12. [Show incomplete rows](practice_programs/12_rows_with_nulls.py) (Beginner): Display rows that have at least one missing value.
13. [Drop mostly empty columns](practice_programs/13_drop_sparse_columns.py) (Intermediate): Remove columns where over half the values are missing.
14. [Forward fill readings](practice_programs/14_forward_fill.py) (Intermediate): Fill sensor gaps with the previous reading.
15. [Estimate a gap](practice_programs/15_interpolate_gap.py) (Intermediate): Estimate missing values between two readings.
16. [Fill a category with the mode](practice_programs/16_fill_mode.py) (Beginner): Fill missing sizes with the most common size.
17. [Remove duplicate emails](practice_programs/17_duplicate_emails.py) (Beginner): Keep the latest record for each email.
18. [Show every duplicated record](practice_programs/18_all_duplicates.py) (Intermediate): Display all copies of repeated invoice numbers.
19. [Standardize headers](practice_programs/19_snake_case_headers.py) (Intermediate): Convert messy headers to snake_case.
20. [Add a column prefix](practice_programs/20_add_prefix.py) (Beginner): Mark all columns as belonging to 2026.
21. [Convert currency text](practice_programs/21_currency_to_number.py) (Intermediate): Turn values such as Rs 1,200 into numbers.
22. [Use the category type](practice_programs/22_category_type.py) (Intermediate): Store clothing sizes in their natural order.
23. [Convert Yes/No to boolean](practice_programs/23_yes_no_boolean.py) (Beginner): Convert answers into True and False.
24. [Weighted average grade](practice_programs/24_weighted_average.py) (Intermediate): Calculate a grade where subjects have different credits.
25. [Average per student](practice_programs/25_row_average.py) (Beginner): Find each student's average across three tests.
26. [Day of highest and lowest sales](practice_programs/26_max_min_labels.py) (Beginner): Name the best and worst sales days.
27. [Running total of savings](practice_programs/27_running_total.py) (Beginner): Show the balance after each deposit.
28. [Monthly growth rate](practice_programs/28_percent_change.py) (Intermediate): Find the percentage change in users each month.
29. [Group ages into bands](practice_programs/29_bin_ages.py) (Intermediate): Label ages as Child, Adult or Senior.
30. [Share of votes](practice_programs/30_group_count_share.py) (Beginner): Find each candidate's percentage of votes.
31. [Temperature range per city](practice_programs/31_group_range.py) (Intermediate): Find the difference between each city's max and min.
32. [Product share inside each region](practice_programs/32_group_percent.py) (Intermediate): Find each sale as a percentage of its region total.
33. [Pivot hours by person and day](practice_programs/33_pivot_hours.py) (Intermediate): Turn a long timesheet into a grid.
34. [Cross-tabulate two categories](practice_programs/34_cross_table.py) (Intermediate): Count pass and fail results by section.
35. [Add a tax rate to products](practice_programs/35_lookup_tax.py) (Beginner): Attach the tax rate of each category and compute tax.
36. [Members of both clubs](practice_programs/36_common_members.py) (Beginner): Find people who joined both clubs.
37. [Stack files and keep the source](practice_programs/37_concat_with_source.py) (Intermediate): Combine two branch tables and remember the branch.
38. [Calculate age](practice_programs/38_age_from_birthdate.py) (Intermediate): Find completed years of age on 1 January 2026.
39. [Find weekend orders](practice_programs/39_weekend_orders.py) (Beginner): Keep orders placed on Saturday or Sunday.
40. [Calculate due dates](practice_programs/40_due_date.py) (Beginner): Add 30 days to each invoice date.
41. [Catch invalid dates](practice_programs/41_invalid_dates.py) (Intermediate): Identify text that is not a real date.
42. [Extract numbers from codes](practice_programs/42_extract_code.py) (Intermediate): Get the number inside product codes.
43. [Search product reviews](practice_programs/43_search_reviews.py) (Beginner): Count reviews that mention battery in any letter case.
44. [Create initials](practice_programs/44_make_initials.py) (Intermediate): Make initials from full names.
45. [Write CSV to a string](practice_programs/45_csv_to_text.py) (Beginner): See the exact CSV text that Pandas writes.
46. [Total a file in chunks](practice_programs/46_read_in_chunks.py) (Intermediate): Sum a column without loading all rows at once.
47. [Export a filtered list to Excel](practice_programs/47_excel_round_trip.py) (Intermediate): Save products that need restocking and read the file back.
48. [Small cleaning pipeline](practice_programs/48_cleaning_pipeline.py) (Intermediate): Clean names, ages and repeated rows in one flow.
49. [Remove impossible values](practice_programs/49_impossible_values.py) (Beginner): Treat ages outside 0 to 120 as missing.
50. [One-table data profile](practice_programs/50_eda_profile.py) (Intermediate): Profile a small dataset in one table.
