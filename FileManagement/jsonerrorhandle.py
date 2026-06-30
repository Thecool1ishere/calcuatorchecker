import json

def safe_read_json(filepath):
    try:
        with open(filepath, "r") as file:
            return(f"File found. Content: \n{json.load(file)}")
    except FileNotFoundError:
         print("The file does not exist.")
    except json.JSONDecodeError:
         print("Wrong JSON format.")
    except PermissionError:
         print("Permission denied. No access")
    return (" ")

print(safe_read_json("demo.json"))