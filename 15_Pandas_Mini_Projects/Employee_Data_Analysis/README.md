# Employee Data Analysis

## Dataset
`employees.csv` (fictional sample data). Columns: Employee_ID, Name, Department, Age, Gender, Salary, Joining_Date, Experience.

## Tasks

1. Load and inspect the data
2. Clean missing values
3. Average and median salary
4. Department salary analysis
5. Highest-paid employees
6. More than 5 years of experience
7. Gender, age and joining distribution
8. Export reports

## How to run

```bash
python employee_data_analysis.py
```

Reports are saved in the `output/` folder.

## Business insights

- The average salary (65,067) is above the median (61,000), so higher salaries pull the average up.
- Finance has the highest average salary (76,000) and HR the lowest (54,667). Finance also has more experience on average.
- 10 of 16 employees have more than 5 years of experience. One experience value is unknown.
- Suggested action: complete the missing salary, age, department and experience records.

## Assumptions and limits

Age is filled with the median and Department with Unknown. Salary and Experience are not guessed. The groups are too small to judge pay fairness.

## Expected output

```text
Shape: (17, 8)
Employee_ID                str
Name                       str
Department                 str
Age                    float64
Gender                     str
Salary                 float64
Joining_Date    datetime64[us]
Experience             float64
dtype: object

Missing values:
Employee_ID     0
Name            0
Department      1
Age             1
Gender          0
Salary          1
Joining_Date    0
Experience      1
dtype: int64

Employees: 16
Average salary: 65066.67
Median salary: 61000.0

Department summary:
            employees  salaries_known  average_salary  highest_salary  average_experience
Department                                                                               
Finance             3               3         76000.0         88000.0                11.0
HR                  3               3         54666.7         67000.0                 8.7
IT                  5               5         70400.0         99000.0                 7.0
Sales               4               3         59333.3         72000.0                 9.3
Unknown             1               1         54000.0         54000.0                 6.0

Top 3 salaries:
  Name Department  Salary
 Gauri         IT 99000.0
Chetan    Finance 88000.0
 Komal         IT 82000.0

Employees with more than 5 years: 10
['Anil', 'Bhavna', 'Chetan', 'Farhan', 'Gauri', 'Komal', 'Lokesh', 'Mitali', 'Ojas', 'Qasim']

Gender by department:
Gender      Female  Male
Department              
Finance          2     1
HR               1     2
IT               3     2
Sales            1     3
Unknown          0     1

Age bands:
Age
Under 30        6
30-39           8
40 and above    2
Name: count, dtype: int64

Joinings per year:
Joining_Date
2014    1
2015    1
2016    1
2017    1
2018    1
2019    2
2020    1
2021    2
2022    2
2023    2
2024    1
2025    1
Name: count, dtype: int64
```
