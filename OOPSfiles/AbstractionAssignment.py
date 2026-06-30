# Create a printing system class that contains a function called functionality. Functionality is an abstract function and the printing function is also abstract. Create different classes that does different processes. Black/white, colored, A3, A5, and A4 have to be included. Make the user able to choose their paper/color.
from abc import abstractmethod, ABC

class PrintingSystem(ABC):
    @abstractmethod
    def functionality(self):
        pass

    @abstractmethod
    def print_document(self):
        pass

class BlackWhiteA3Printer(PrintingSystem):
    def functionality(self):
        print("Black and White Printing on A3")

    def print_document(self):
        print("Printing document in Black and White on A3 size")

class BlackWhiteA4Printer(PrintingSystem):
    def functionality(self):
        print("Black and White Printing on A4")

    def print_document(self):
        print("Printing document in Black and White on A4 size")

class BlackWhiteA5Printer(PrintingSystem):
    def functionality(self):
        print("Black and White Printing on A5")

    def print_document(self):
        print("Printing document in Black and White on A5 size")

class ColorA3Printer(PrintingSystem):
    def functionality(self):
        print("Color Printing on A3")

    def print_document(self):
        print("Printing document in Color on A3 size")

class ColorA4Printer(PrintingSystem):
    def functionality(self):
        print("Color Printing on A4")

    def print_document(self):
        print("Printing document in Color on A4 size")

class ColorA5Printer(PrintingSystem):
    def functionality(self):
        print("Color Printing on A5")

    def print_document(self):
        print("Printing document in Color on A5 size")

def settings():
    print("Choose color mode:")
    print("1. Black and White")
    print("2. Color")
    color_choice = input("Enter choice (1 or 2): ")

    print("Choose paper size:")
    print("1. A3")
    print("2. A4")
    print("3. A5")
    size_choice = input("Enter choice (1, 2, or 3): ")

    printer = None

    if color_choice == "1":
        if size_choice == "1":
            printer = BlackWhiteA3Printer()
        elif size_choice == "2":
            printer = BlackWhiteA4Printer()
        elif size_choice == "3":
            printer = BlackWhiteA5Printer()
    elif color_choice == "2":
        if size_choice == "1":
            printer = ColorA3Printer()
        elif size_choice == "2":
            printer = ColorA4Printer()
        elif size_choice == "3":
            printer = ColorA5Printer()

    if printer:
        printer.functionality()
        printer.print_document()
    else:
        print("Invalid selection.")


settings()