# # class Parent():
# #     def __init__(self):
# #         print(":D Constructor Parent")
# #     def printval():
# #         print("Hello from base")

# # class Child(Parent):
# #     def __init__(self):
# #         print(":D Constructor Child")
# #     def printnum(self):
# #         print(f"The number is {2}")

# # obj1 = Child
# # obj2 = Parent()
# # obj1.printval()

# # class BankAccount:
# #     def __init__(self, name, pin, account_number, balance=0):
# #         self.name = name
# #         self.__pin = pin
# #         self.__account_number = account_number
# #         self.balance = balance
# #         print(f"Account created for {self.name}.")

# #     def __del__(self):
# #         print(f"Account for {self.name} closed.")

# # class BankOneAccount(BankAccount):
# #     interest_rate = 0.05
# #     fee = 5

# #     def __init__(self, name, pin, account_number, balance=0):
# #         BankAccount.__init__(self, name, pin, account_number, balance)
# #         self.interest_rate = BankOneAccount.interest_rate
# #         self.fee = BankOneAccount.fee

# #     def apply_interest(self):
# #         self.balance += self.balance * self.interest_rate

# #     def deduct_fee(self):
# #         self.balance -= self.fee


# class HondaPilot2007:
#     def _init_(self):
#         a = "1000CC"
#         self.enginepower = a
#         b = "Sedan"
#         self.cartype = b
#         c = "18kmph"
#         self.mileage = c
        
#     def overalltechfeatures(self):
#         print("This car has radio enfotainment system, sunroof is not present, ventilated seats not present, reverse camera is present")
        
        
# class HondaPilot2012(HondaPilot2007):
#       def modificationsfrom2012(self):
#           self.mileage = "15kmph"
#           print("Mileage was changed from 18-15")
          
#       def overalltechfeatures(self):
#         print("This car has digital enfotainment system, sunroof is present, ventilated seats not present, reverse camera is present")
        
# class HondaPilot2017(HondaPilot2012):
#     def modificationsfrom2017(self):
#         self.enginepower = "1350CC"
#         self.mileage = "18kmph"
#         print("Mileage was changed to 18kmph and engine used has 1350CC")
        
#     def overalltechfeatures(self):
#         print("This car has digital enfotainment system, panomromic sunroof is present, ventilated seats present, reverse camera is present")

#         class Turnaround1:
#     def __init__(self,model_ID, launch_year , star_features):
#         self.model_ID = model_ID
#         self.launch_year = launch_year
#         self.star_features = star_features
        
#     def __del__(self):
#         print("This model is no longer in production")
        
# class PS3:
#     def ps3data(self):
#         self.datafromps3 = "Data fetched from ps3"
# class Nintendo:
#     def nintendodata(self):
#         self.datafromnintendo = "Data fetched from nintendo"
        
# class Turnaround2(Turnaround1,PS3,Nintendo):
#      def indepthfeatures(self):
#          super().ps3data()
#          super().nintendodata()

