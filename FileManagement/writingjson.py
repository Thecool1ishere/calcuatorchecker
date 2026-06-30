import json

data = [
    {"Name": "Keshav",
    "Age":14},
    {"Name": "Aryan",
    "Age":26}
]

with open("demo.json","w") as file:
    json.dump(data,file)