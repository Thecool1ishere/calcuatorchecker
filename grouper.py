import os

path = "Notes"

files = []
pycounter = 0
txtcounter = 0
jsoncounter = 0
csvcounter = 0
jpgcounter = 0
xlscounter = 0
for i in os.listdir(path):
    if i.endswith(".py"):
        pycounter += 1
        files.append(i)
for i in os.listdir(path):
    if i.endswith(".txt"):
        txtcounter += 1
        files.append(i)
for i in os.listdir(path):
    if i.endswith(".json"):
        jsoncounter += 1
        files.append(i)
for i in os.listdir(path):
    if i.endswith(".csv"):
        csvcounter += 1
        files.append(i)
for i in os.listdir(path):
    if i.endswith(".jpg"):
        jpgcounter += 1
        files.append(i)
for i in os.listdir(path):
    if i.endswith(".xls"):
        xlscounter += 1
        files.append(i)

        print(f"Number of .py files: {pycounter}")
        print(f"Number of .txt files: {txtcounter}")
        print(f"Number of .json files: {jsoncounter}")
        print(f"Number of .csv files: {csvcounter}")
        print(f"Number of .jpg files: {jpgcounter}")
        print(f"Number of .xls files: {xlscounter}")
        print(f"File names : {files}")