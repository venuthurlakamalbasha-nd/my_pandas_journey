"""
Example 03: Read and write Excel

Topic: CSV and Excel

Purpose:
Save two sheets to one workbook and read one back.
"""

from pathlib import Path

import pandas as pd

out_dir = Path(__file__).resolve().parent / "output"
out_dir.mkdir(exist_ok=True)
path = out_dir / "report.xlsx"

sales = pd.DataFrame({"item": ["Pen", "Bag"], "sales": [500, 900]})
stock = pd.DataFrame({"item": ["Pen", "Bag"], "stock": [20, 4]})

with pd.ExcelWriter(path) as writer:
    sales.to_excel(writer, sheet_name="Sales", index=False)
    stock.to_excel(writer, sheet_name="Stock", index=False)

print(pd.read_excel(path, sheet_name="Stock"))
print(pd.ExcelFile(path).sheet_names)

# Expected Output:
#   item  stock
# 0  Pen     20
# 1  Bag      4
# ['Sales', 'Stock']
