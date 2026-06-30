class String:
    device = "default"
    a = 0
    def __init__(self):
        print("This is a string instrument")
    def requirement(self,devicepara , apara):
        self.device = devicepara
        self.a = apara
        print(f"As of this {self.device} we need {self.a} strings")
        
    def playingmethod():
        print("Done by vibrating strings")

        
    def __del__(self):
        print("Destructor called, object is being deleted")
        
        
        
guitar = String()
violen = String()
cello = String()
# guitar.device = "guitar"
# print(guitar.device)
# violen.device = "violen"

guitar.requirement("guitar",6)
guitar.requirement("violen",4)
print(guitar.device)
print(violen.device)
# violen.requirement()
# cello.requirement()
