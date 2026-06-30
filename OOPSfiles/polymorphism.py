#Duck Typing
# class Car:
#     def sound(self):
#         print("Quieter than most of the transportation vehicles")
#     def tyres(self):
#         print("Has fixed 4 tyres")    
# class Truck(Car):
#     def tyres(self):
#         print("May have 4-8 tyres")
        
# def intermediate(object):
#     object.sound()
    
# duck = Car()
# squirrel = Truck()
# intermediate(duck)
# intermediate(squirrel)
class Plane:
    def __init__(self, type):
        self.vehicle = "plane"
        self.type = type

    def seats(self):
        pass

class PassengerPlane(Plane):
    def seats(self):
        print("200-300 seats")

class FighterJet(Plane):
    def seats(self):
        print("2 seats")

def show_seats(obj):
    obj.seats()

p1 = PassengerPlane("passenger")
f1 = FighterJet("fighter")
show_seats(p1)
show_seats(f1)

class MiniTruck:
    def Role(self, role="carrier",cost="4 Lakhs",brand="Mahindra"):
        self.role = role
        self.cost = cost
        self.brand = brand
        print(role,cost,brand)
        if self.brand == "Tata":
            self.cost = "10 Lakhs"

obj1 = MiniTruck()
obj2 = MiniTruck()
obj1.Role()
obj2.Role(role="Travel",cost="10 Lakhs",brand="Tata")

class Coordinates:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        
    def __mul__(self,other):
        return Coordinates(self.x + other.x, self.y + other.y) 
        
obj1 = Coordinates(1,2)
obj2 = Coordinates(2,3)
obj3 = obj1 + obj2
print(f"The new equation is: {obj3.x} + {obj3.y}i")