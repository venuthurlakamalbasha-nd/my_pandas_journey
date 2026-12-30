# MY PANDAS JOURNEY 🐼

### Learning Data Analysis with Python Pandas

A beginner-to-intermediate collection of notes, examples, practice programs
and mini-projects. All datasets are small, fictional samples.

## Learning objectives
- Create and select data with Series and DataFrames.
- Inspect and clean messy data.
- Group, combine and summarize data.
- Perform basic exploratory data analysis.
- Prepare clean data for visualization and machine learning.

## Installation
Requires Python 3.11 or later.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## How to run
```bash
python 01_Pandas_Introduction/examples/01_import_pandas.py
python 15_Pandas_Mini_Projects/Sales_Data_Analysis/sales_data_analysis.py
```
Expected outputs are written as comments at the end of each file. They were
produced with pandas 3.0; other versions may display types differently.

## What is inside
| Content | Count |
|---|---|
| Worked examples | 42 |
| Topic practice programs | 26 |
| Main practice programs ([folder 14](14_Pandas_Practice_Programs/README.md)) | 50 |
| Mini-projects | 3 |

## Mini-projects
- [Student Performance Analysis](15_Pandas_Mini_Projects/Student_Performance_Analysis/README.md): marks, attendance and department results.
- [Sales Data Analysis](15_Pandas_Mini_Projects/Sales_Data_Analysis/README.md): revenue by product, region and month.
- [Employee Data Analysis](15_Pandas_Mini_Projects/Employee_Data_Analysis/README.md): salary, experience and workforce mix.

## Datasets
The files include missing values and a duplicate row on purpose.

| File | Content |
|---|---|
| `datasets/students.csv` | Marks and attendance |
| `datasets/sales.csv` | Orders from January to June 2026 |
| `datasets/employees.csv` | Employee records |

Each mini-project also has its own copy so that it can run by itself.

## Repository structure
```text
My-Pandas-Journey/
├── README.md
├── LEARNING_ROADMAP.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── datasets/
├── 01_Pandas_Introduction/
├── 02_Pandas_Series/
├── 03_Pandas_DataFrame/
├── 04_Data_Selection_And_Indexing/
├── 05_Data_Inspection/
├── 06_Data_Cleaning/
├── 07_Data_Manipulation/
├── 08_Pandas_Functions/
├── 09_Grouping_And_Aggregation/
├── 10_Merging_And_Combining/
├── 11_String_And_Date_Operations/
├── 12_CSV_And_Excel/
├── 13_Exploratory_Data_Analysis/
├── 14_Pandas_Practice_Programs/
└── 15_Pandas_Mini_Projects/
    ├── Student_Performance_Analysis/
    ├── Sales_Data_Analysis/
    └── Employee_Data_Analysis/
```

## Technologies
Python 3, pandas, NumPy, openpyxl, Git and GitHub.

## Learning progress tracker
- [ ] [01. Pandas Introduction](01_Pandas_Introduction/README.md)
- [ ] [02. Pandas Series](02_Pandas_Series/README.md)
- [ ] [03. Pandas DataFrame](03_Pandas_DataFrame/README.md)
- [ ] [04. Data Selection and Indexing](04_Data_Selection_And_Indexing/README.md)
- [ ] [05. Data Inspection](05_Data_Inspection/README.md)
- [ ] [06. Data Cleaning](06_Data_Cleaning/README.md)
- [ ] [07. Data Manipulation](07_Data_Manipulation/README.md)
- [ ] [08. Pandas Functions](08_Pandas_Functions/README.md)
- [ ] [09. Grouping and Aggregation](09_Grouping_And_Aggregation/README.md)
- [ ] [10. Merging and Combining Data](10_Merging_And_Combining/README.md)
- [ ] [11. String and Date Operations](11_String_And_Date_Operations/README.md)
- [ ] [12. CSV and Excel](12_CSV_And_Excel/README.md)
- [ ] [13. Exploratory Data Analysis](13_Exploratory_Data_Analysis/README.md)
- [ ] [14. Pandas Practice Programs](14_Pandas_Practice_Programs/README.md)
- [ ] Project: Student Performance Analysis
- [ ] Project: Sales Data Analysis
- [ ] Project: Employee Data Analysis

## Future improvements
- Add charts with Matplotlib and Seaborn.
- Add automated tests and a GitHub Actions check.
- Analyze a larger public dataset.
- Build a first machine learning model with scikit-learn.

## License
[MIT](LICENSE)
