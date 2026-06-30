f = open("FileManagement\\test.txt","r+")
f.write("this is a test")
f.seek(0)
print(f.read())

f2 = open("FileManagement\\test.txt","a")
f2.write("\nthis is added on")