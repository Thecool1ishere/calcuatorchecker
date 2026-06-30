import csv
data = [
    {"Name": "Keshav", "Age": "14", "Grade": "9"},
    {"Name": "Wyatt", "Age": "15", "Grade": "9"},
    {"Name": "Austin", "Age": "18", "Grade": "12"},
]
names = ["Name", "Age", "Grade"]

with open("students.csv", "w") as file:
    write = csv.DictWriter(file, fieldnames=names)
    write.writeheader()
    write.writerows(data)
    print("studnets.csv created")