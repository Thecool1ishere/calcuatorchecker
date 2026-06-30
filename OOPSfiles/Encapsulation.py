class Account:
    name = ""
    __accountno = 0
    balance = 0
    def getter(self):
        otp = "1132"
        inp = input("Enter OTP you registered: ")
        if otp == inp:
            print(self.__accountno)
            print(self.balance)
        else:
            print("Invalid OTP")

    def setter(self):
        otp = "1132"
        inp = input("Enter OTP you registered: ")
        if otp == inp:
            self.__accountno = int(input("Enter your account number: "))
            self.balance = int(input("Enter your balance: "))
        else:
            print("Invalid OTP")
account1 = Account()
# print(account1.__accountno) #Private so not visible because __
# print(account1._Account__accountno) #Accessing private variable using name of class
print(account1.getter()) #Accessing private variable using getter function
print(account1.setter()) #Accessing private variable using setter function
print(account1.getter()) #Accessing private variable using getter function



