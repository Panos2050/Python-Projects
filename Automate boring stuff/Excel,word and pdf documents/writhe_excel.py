import openpyxl

wb = openpyxl.Workbook()
sheet = wb["Sheet"]

sheet["A1"] = 42
print(sheet["A1"].value)

wb.save("example_2.xlsx")
