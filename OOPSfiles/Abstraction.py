from abc import abstractmethod,ABC
class StringInstrument(ABC):
    def __init__(self):
        print("yay constructor created")
    @abstractmethod
    def implementation(self):
        print("Using strings and tuning them correctly")

    def newfun(self):
        print("Just new func")
        
    def __del__(self):
        print("object destroyed")
class Guitar(StringInstrument):
    def implementation(self):
        print("New implementation")
    def size(self):
        print("Portable and handy")
        
objgu = Guitar()
objgu.implementation()
objgu.newfun()