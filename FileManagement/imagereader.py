i = open("FileManagement\image2.jpg","rb")

# j = open("FileManagement\\video.mp4","rb")
# print(j.read())

data = i.read()

with open("newfile.jpg","wb") as f:
    f.write(data)