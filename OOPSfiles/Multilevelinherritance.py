class PS1:
    def _init_(self):
        gpu = "1000kb"
        self.gpupower = gpu
        ram = "800kb"
        self.rampower = ram
        storage = "1gb"
        self.storagepower = storage
    def otherfeatures(self):
        print("Has no mouse click buttons, no touch controls, has 120p graphics, can run a max of 10fps, can support 4 games, wifi is max 3mbps")

class PS2(PS1):
    def modificationsofPS2(self):
        self.gpu = "1gb"
        self.ram = "1000kb"
        self.storage = "2gb"
    def otherfeatures(self):
        print("Has no mouse click buttons, no touch controls, has 520p graphics, can run a max of 22fps, can support 7 games, wifi is max 10mbps")

class PS3(PS2):
    def modificationsofPS3(self):
        self.gpu = "3gb"
        self.ram = "1gb"
        self.storage = "5gb"
    def otherfeatures(self):
        print("Has no mouse click buttons, no touch controls, has 780p graphics, can run a max of 30fps, can support 12 games, wifi is max 30mbps")

class PS4(PS3):
    def modificationsofPS4(self):
        self.gpu = "6gb"
        self.ram = "8gb"
        self.storage = "128gb"
    def otherfeatures(self):
        print("Has no mouse click buttons, touch controls, has 1080p graphics, can run a max of 50fps, can support 100 games, wifi is max 100mbps")

class PS5(PS4):
    def modificationsofPS5(self):
        self.gpu = "12gb"
        self.ram = "16gb"
        self.storage = "1tb"
    def otherfeatures(self):
        print("Can have mouse click buttons, touch controls, has 1440p graphics, can run a max of 60fps, can support 250 games, wifi is max 144mbps")

    def __del__(PS5):
        print("Object PS5 deleted")

obj1=PS1()
obj2=PS2()
obj3=PS3()
obj4=PS4()
obj5=PS5()
