dict1 = {
    "User1": "12345",
    "User2": "67890",
    "User3": "45678",
    "User4": "56789",
    "User5": "78901"
}

class Users:
    def __init__(self, users_dict):
        self.users_dict = users_dict

    def login(self):
        name = input("Enter username: ")
        password = input("Enter password: ")
        if name in self.users_dict and self.users_dict[name] == password:
            print("Login Successful")
        else:
            print("Invalid Credentials, Please Retry")


user_system = Users(dict1)
user_system.login()
