a = open("newfile.jpg","rb")
b = open("copyofnewfile.jpg","wb")
c = a.read()
b.write(c)