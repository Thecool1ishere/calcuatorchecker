class Account:
    def __init__(self):
        self.Username = input("Enter Username: ")
        self.__password = input("Enter Password: ")
        self.__balance = 1000
    def getter(self):
        inp = input("Enter the Username you registered: ")
        inp2 = input("Enter the Password you registered: ")
        if self.Username == inp and inp2 == self.__password:
            print(self.__balance)
            while True:
                a = input("Would you like to deposit, withdraw, or none? ")
                if a == "deposit":
                    b = input("How much do you want to deposit? ")
                    self.__balance += int(b)
                    print(self.__balance)
                    continue                
                elif a == "withdraw":
                    b = input("How much do you want to withdraw? ")
                    self.__balance -= int(b)
                    print(self.__balance)
                    continue
                elif a == "none":
                    break
        else:
            print("Invalid User or Password, try again")

    def setter(self):
        inp = input("Enter the Username you registered: ")
        inp2 = input("Enter the Password you registered: ")
        if self.Username == inp and inp2 == self.__password:
            self.Username = input("Enter your new Username: ")
            self.__password = input("Enter your new password: ")
        else:
            print("Invalid OTP")

account = Account()
# print(account1.__accountno) #Private so not visible because __
# print(account1._Account__accountno) #Accessing private variable using name of class
account.getter() #Accessing private variable using getter function
account.setter() #Accessing private variable using setter function
account.getter() #Accessing private variable using getter function
