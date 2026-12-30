"""
Mini Project 1: Student Performance Analysis

Purpose:
Clean student marks and attendance data, then report performance by
student and department.
"""

from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
OUTPUT = HERE / "output"
PASS_MARK = 40
MIN_ATTENDANCE = 75

# Step 1: Load the dataset
raw = pd.read_csv(HERE / "students.csv")

# Step 2: Inspect the dataset
print("Shape:", raw.shape)
print(raw.head(3).to_string(index=False))

# Step 3: Find missing values and duplicates
print("\nMissing values:")
print(raw.isna().sum())
print("Duplicate rows:", raw.duplicated().sum())

# Step 4: Clean the dataset
df = raw.drop_duplicates().copy()
# Make department names consistent
df["Department"] = df["Department"].str.strip().str.title()
# Missing marks and attendance are NOT guessed: inventing them could
# wrongly pass or fail a student

# Step 5: Calculate average, highest and lowest marks
print("\nAverage marks:", round(df["Marks"].mean(), 2))
columns = ["Student_Name", "Department", "Marks"]
print("Highest:")
print(df.loc[df["Marks"] == df["Marks"].max(), columns].to_string(index=False))
print("Lowest:")
print(df.loc[df["Marks"] == df["Marks"].min(), columns].to_string(index=False))

# Step 6: Pass, Fail or Not Assessed
df["Result"] = "Fail"
df.loc[df["Marks"] >= PASS_MARK, "Result"] = "Pass"
df.loc[df["Marks"].isna(), "Result"] = "Not Assessed"
print("\nResults:")
print(df["Result"].value_counts())
print("Failed:", df.loc[df["Result"] == "Fail", "Student_Name"].tolist())

# Step 7: Department-wise performance
summary = df.groupby("Department").agg(
    students=("Student_ID", "count"),
    assessed=("Marks", "count"),
    average_marks=("Marks", "mean"),
    passed=("Result", lambda r: (r == "Pass").sum()),
    average_attendance=("Attendance", "mean"),
)
# Pass rate uses only students who have marks
summary["pass_rate"] = summary["passed"] / summary["assessed"] * 100
summary = summary.round(1)
print("\nDepartment summary:")
print(summary.to_string())

# Step 8: Attendance below the limit
low = df[df["Attendance"] < MIN_ATTENDANCE]
print("\nAttendance below 75%:")
print(low[["Student_Name", "Attendance", "Marks"]].to_string(index=False))
missing = df.loc[df["Attendance"].isna(), "Student_Name"].tolist()
print("Attendance not recorded:", missing)

# Step 9: Performance summary and export
group = df["Attendance"].lt(MIN_ATTENDANCE).map(
    {True: "Below 75", False: "75 or more"})
known = df["Attendance"].notna()
print("\nAverage marks by attendance group:")
print(df[known].groupby(group[known])["Marks"].mean().round(1))

OUTPUT.mkdir(exist_ok=True)
df.to_csv(OUTPUT / "clean_students.csv", index=False)
summary.to_csv(OUTPUT / "department_summary.csv")

# Expected Output:
# Shape: (17, 7)
# Student_ID Student_Name Gender       Department  Subject  Marks  Attendance
#        S01        Aarav   Male Computer Science   Python   88.0        92.0
#        S02         Diya Female Computer Science   Python   95.0        96.0
#        S03        Kabir   Male      Electronics Circuits   35.0        68.0
#
# Missing values:
# Student_ID      0
# Student_Name    0
# Gender          0
# Department      0
# Subject         0
# Marks           1
# Attendance      1
# dtype: int64
# Duplicate rows: 1
#
# Average marks: 65.6
# Highest:
# Student_Name       Department  Marks
#         Diya Computer Science   95.0
# Lowest:
# Student_Name Department  Marks
#       Vivaan Mechanical   29.0
#
# Results:
# Result
# Pass            12
# Fail             3
# Not Assessed     1
# Name: count, dtype: int64
# Failed: ['Kabir', 'Vivaan', 'Nisha']
#
# Department summary:
#                   students  assessed  average_marks  passed  average_attendance  pass_rate
# Department
# Computer Science         6         5           73.0       4                86.0       80.0
# Electronics              5         5           62.0       4                80.8       80.0
# Mechanical               5         5           61.8       4                76.8       80.0
#
# Attendance below 75%:
# Student_Name  Attendance  Marks
#        Kabir        68.0   35.0
#        Rohan        74.0    NaN
#       Vivaan        60.0   29.0
#        Priya        72.0   44.0
#        Kavya        70.0   55.0
# Attendance not recorded: ['Isha']
#
# Average marks by attendance group:
# Attendance
# 75 or more    75.4
# Below 75      40.8
# Name: Marks, dtype: float64
