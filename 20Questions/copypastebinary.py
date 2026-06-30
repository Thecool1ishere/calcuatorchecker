a = open("helloworld.txt","rb")
contents = a.read()
b = open("copyofhelloword.txt","wb")
b.write(contents)