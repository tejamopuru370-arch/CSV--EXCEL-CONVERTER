import csv

data = [
    ['ID', 'Name', 'Department', 'Salary'],
    [101, 'Alice Johnson', 'Data Science', 85000],
    [102, 'Bob Smith', 'AI Engineering', 92000],
    [103, 'Charlie Davis', 'Machine Learning', 88000]
]

with open('Sample.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerows(data)

print("Sample.csv created successfully") 