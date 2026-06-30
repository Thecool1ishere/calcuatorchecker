import csv

count = 0
with open("students.csv", "r") as file:
    reader1 = csv.reader(file)

    for i in reader1:
        print(i)
        count +=1
        print(count)