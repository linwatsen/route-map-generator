import openpyxl
import pandas as pd
import os

file_path = "M_1150506_Y24(509593).xlsx"

print("Exists:", os.path.exists(file_path))

try:
    wb = openpyxl.load_workbook(file_path, read_only=True)
    print("Sheet names:", wb.sheetnames)
    ws = wb.active
    print("Active sheet title:", ws.title)
    
    # 讀取前 20 行
    for r in range(1, 25):
        row_values = [ws.cell(row=r, column=c).value for c in range(1, 15)]
        if any(row_values):
            print(f"Row {r}: {row_values}")
except Exception as e:
    print("Error reading with openpyxl:", e)

try:
    df = pd.read_excel(file_path)
    print("Pandas head:")
    print(df.head(10))
except Exception as e:
    print("Error reading with pandas:", e)
