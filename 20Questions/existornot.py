import os
a = open("helloworld.txt","r")
if os.path.exists("helloworld.txt"):
    print("File exists. Printing contents:")
    print(a.read())
else:
    print("File not found")