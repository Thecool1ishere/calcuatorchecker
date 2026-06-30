class String:
    name = "default"
    a = 0
    # def __init__(self,namepara,apara):
    #     self.name = namepara
    #     self.a = apara
    #     print(self.name)
    #     print("Constructor called")
        
    # def __init__():
    #     print("Default Constructor called")
        
    # def requirement(self,devicepara , apara):
    #     self.device = devicepara
    #     self.a = apara
    #     print(f"As of this {self.device} we need {self.a} strings")
    def __init__(self,name="",a=0):
        if(name == "" and a == 0):
            name = input("Enter your name: ")
            print(f"Default constructor called")
           
           
        else:
            print("Parameterised constructor called")
    
        
    def playingmethod():
        print("Done by vibrating strings")
        
    def __del__(self):
        print("Destructor called")
        
    
        
        
guitar = String("keshav",1)
drum = String()
violen = String("avyan",2)
cello = String("advik",3)

# guitar.device = "guitar"

# print(guitar.device)
# violen.device = "violen"


# guitar.requirement()
# guitar.requirement()
# print(guitar.device)
# print(violen.device)
# violen.requirement()
# cello.requirement()






