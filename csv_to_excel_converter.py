import csv
import openpyxl

# 1. Read the CSV data
csv_data = []
with open('Sample.csv', encoding='utf-8') as file_obj:
    reader = csv.reader(file_obj)
    for row in reader:
        csv_data.append(row)

# 2. Create a new Excel Workbook
wb = openpyxl.Workbook()
sheet = wb.active
sheet.title = "Converted Data" # Optional: gives the sheet a name

# 3. Write the CSV data into the Excel sheet
for row in csv_data:
    sheet.append(row)

# 4. Save the Excel file
wb.save('Sample.xlsx')
print("Success: Sample.xlsx has been created!")