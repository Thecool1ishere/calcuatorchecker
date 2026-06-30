import random

class BankAccountOne:
    def __init__(self, name, pin, account_number, balance=0):
        self.name = name
        self.__pin = pin
        self.__account_number = account_number
        self.balance = balance
        print(f"Account created for {self.name} in Bank One.")

    def __del__(self):
        print(f"Account for {self.name} in Bank One closed.")

    def get_account_number(self, pin):
        if pin == self.__pin:
            return self.__account_number
        else:
            print("Incorrect PIN for Bank One.")


class BankAccountTwo:
    def __init__(self, name, pin, account_number, balance=0):
        self.name = name
        self.__pin2 = pin
        self.__account_number2 = account_number
        self.balance2 = balance
        print(f"Account created for {self.name} in Bank Two.")

    def __del__(self):
        print(f"Account for {self.name} in Bank Two closed.")

    def get_account_number2(self, pin):
        if pin == self.__pin2:
            return self.__account_number2
        else:
            print("Incorrect PIN for Bank Two.")


class User(BankAccountOne, BankAccountTwo):  
    def __init__(self, name, pin1, acc_num1, bal1, pin2=None, acc_num2=None, bal2=None):
        BankAccountOne.__init__(self, name, pin1, acc_num1, bal1)
        BankAccountTwo.__init__(self, name, pin2, acc_num2, bal2)

    def apply_interest(self):
        self.balance += self.balance * 0.05 

    def deduct_fee(self):
        self.balance -= 100 

def send_otp():
    otp = random.randint(1000, 9999)
    print(f"OTP sent: {otp}")  
    return otp

name = input("Enter your name: ")
otp = send_otp()
user_otp = int(input("Enter the OTP sent to you: "))
if user_otp == otp:
    pin1 = input("Enter your PIN for Bank One: ")
    acc_num1 = input("Enter your account number for Bank One: ")
    bal1 = int(input("Enter initial balance for Bank One: "))

    user1 = User(name, pin1, acc_num1, bal1)
    user1.apply_interest()
    user1.deduct_fee()
    print(f"Balance after interest and fee in Bank One: {user1.balance}")

    entered_pin1 = input("Enter your PIN for Bank One to view account number: ")
    acc_num_one = user1.get_account_number(entered_pin1)
    if acc_num_one:
        print(f"Your account number in Bank One is: {acc_num_one}")

    del user1
else:
    print("Incorrect OTP. Access denied.")
