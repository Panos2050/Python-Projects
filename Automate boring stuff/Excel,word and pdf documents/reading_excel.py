import openpyxl
import os

# Change to script's directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Load the workbook
workbook = openpyxl.load_workbook("example.xlsx")

# Access the sheet by name
sheet = workbook["Sheet1"]  # Use the correct capitalization
cell = sheet.cell(row=1,column=3)

for i in range(1,8):
    print(i, sheet.cell(column=i, row=2).value)