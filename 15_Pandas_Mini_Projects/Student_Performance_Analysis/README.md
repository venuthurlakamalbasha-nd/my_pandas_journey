# Student Performance Analysis

## Dataset
`students.csv` (fictional sample data). Columns: Student_ID, Student_Name, Gender, Department, Subject, Marks, Attendance.

## Tasks

1. Load and inspect the data
2. Find missing values and duplicates
3. Clean department names
4. Average, highest and lowest marks
5. Pass (40 or more), Fail and Not Assessed
6. Department performance
7. Attendance below 75%
8. Export a performance summary

## How to run

```bash
python student_performance_analysis.py
```

Reports are saved in the `output/` folder.

## Business insights

- 12 of the 15 students with marks passed (80%). One student has no marks and is reported as Not Assessed.
- Computer Science has the highest average (73.0). All three departments have the same 80% pass rate.
- Students below 75% attendance averaged 40.8 marks, against 75.4 for the others. This is an association in a small sample, not proof of cause.
- Suggested action: follow up with Kabir, Vivaan and Nisha, and complete the missing records.

## Assumptions and limits

Missing marks and attendance are left empty because guessing them could change a student's result. Each department studies a different subject, so department averages are not a like-for-like comparison.

## Expected output

```text
Shape: (17, 7)
Student_ID Student_Name Gender       Department  Subject  Marks  Attendance
       S01        Aarav   Male Computer Science   Python   88.0        92.0
       S02         Diya Female Computer Science   Python   95.0        96.0
       S03        Kabir   Male      Electronics Circuits   35.0        68.0

Missing values:
Student_ID      0
Student_Name    0
Gender          0
Department      0
Subject         0
Marks           1
Attendance      1
dtype: int64
Duplicate rows: 1

Average marks: 65.6
Highest:
Student_Name       Department  Marks
        Diya Computer Science   95.0
Lowest:
Student_Name Department  Marks
      Vivaan Mechanical   29.0

Results:
Result
Pass            12
Fail             3
Not Assessed     1
Name: count, dtype: int64
Failed: ['Kabir', 'Vivaan', 'Nisha']

Department summary:
                  students  assessed  average_marks  passed  average_attendance  pass_rate
Department                                                                                
Computer Science         6         5           73.0       4                86.0       80.0
Electronics              5         5           62.0       4                80.8       80.0
Mechanical               5         5           61.8       4                76.8       80.0

Attendance below 75%:
Student_Name  Attendance  Marks
       Kabir        68.0   35.0
       Rohan        74.0    NaN
      Vivaan        60.0   29.0
       Priya        72.0   44.0
       Kavya        70.0   55.0
Attendance not recorded: ['Isha']

Average marks by attendance group:
Attendance
75 or more    75.4
Below 75      40.8
Name: Marks, dtype: float64
```
