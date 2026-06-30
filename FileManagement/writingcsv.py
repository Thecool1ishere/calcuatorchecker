import csv

with open("demo.csv","w",newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name","Age"])
    writer.writerow(["Aryan",26])
    writer.writerow(["Keshav",14])
print("File was created!")