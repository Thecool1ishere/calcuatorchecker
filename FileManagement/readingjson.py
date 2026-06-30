import json
with open("demo.json","r") as file:
    data = json.load(file)
    print(data)