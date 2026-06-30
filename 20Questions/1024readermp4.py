a = open("video.mp4","rb")
counter = 0
while True:
    b = a.read(1024)
    print(b)