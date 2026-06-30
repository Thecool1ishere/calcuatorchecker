try:
    with open("randomfilethatIdonthave.txt", "r") as file:
        print(f"File found. Content: \n {file.read()}" )
except FileNotFoundError:
    print("The file does not exist.")