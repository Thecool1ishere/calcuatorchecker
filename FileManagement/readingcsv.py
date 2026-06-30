import csv

with open("demo.csv","r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)
