class Console1:
    def __init__(self,serialnumber, creationdate ):
        self.serialnumber = serialnumber
        self.creationdate = creationdate
    def console1features(self):
        self.console1features = "mouse click buttons, 1440p graphics, max 120fps"
        
class PS3:
    def ps3features(self):
        self.ps3features = "touch controls, 1080p graphics, max 60fps"

class Nintendo:
    def nintendofeatures(self):
        self.nintendofeatures = "handheld, touchscreen, max 65fps"
        
class Console2(Console1,PS3,Nintendo):
     def Console2features(self):
         super().ps3features()
         super().nintendofeatures()
         super().console1features()
     def Console2features(self):
         print("This console takes features from PS3 and Nintendo and Console1 and adds a few features")
     def uniquefeature2(self):
         print("This console has VR support, 4k graphics, max 120fps, can support 500 games")

class Console3(Console2):
        def Console3features(self):
            super().Console2features()
        def Console3features(self):
            print("This console takes features from PS3 and Nintendo and Console2 and adds a few features")
        def uniquefeature3(self):
            print("This console has AR support, 8k graphics, max 240fps, can support 1000 games")
def __del__(self):
    print("This model is no longer in production")
        
obj1=Console1("SN12345","2020-01-01")
obj2=Console2("SN54321","2021-01-01")
obj3=Console3("SN67890","2022-01-01")
obj2.Console2features()
obj2.uniquefeature2()
obj3.Console3features() 
obj3.uniquefeature3()
del obj3
del obj2
del obj1
