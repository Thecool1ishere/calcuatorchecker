import csv

adults = []
with open("students.csv", "r") as file:
    reader1 = csv.DictReader(file)
    for i in reader1:
        if float(i["Age"])>=18:
            adults.append(i)
print(adults)
with open("adults.csv", "w") as file:
    writer = csv.DictReader(file, fieldnames=["Name", "Age", "Grade"])
    writer.writeheader()
    writer.writerows(adults)