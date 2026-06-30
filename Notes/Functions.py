# list1 = [1,2,3,4,5,6,7,8,9,10]
# def greet():
#     for i in list1:
#         name = input("Enter Name: ")
#         print("Hello", name)
# return "hello" would return hello

# def greet(name):
#     return f"Hello, {name}"
# name = input("Name: ")
# a = greet(name)
# print(a)

#Make a def function that checks email, name, and password and stores it in a dictionary. For the email use .endswith to find if it ends with .com and has an @ symbol
Stoda ={

}
def Webchecker():  
    empa = []
    name = input("Hello welcome to the website. Please state your name : ")
    ei = input("What is your email : ")
    ei.endswith(".com") and "@" in ei
    empa.append(ei)
    uppercase = 0
    lowercase = 0
    number = 0
    a = input("Enter your password. It has to be 8 long, and include 1 uppercase, 1 lowercase, 1 special symbol, and 1 number: ")
    for i in a:
        if i.isupper():
            uppercase += 1
        elif i.islower():
            lowercase += 1
        elif i.isdigit():
            number += 1

    if len(a) >= 8 and uppercase >= 1 and lowercase >= 1 and number >= 1 and not a.isalnum():
        print("Valid password")
        empa.append(a)
    else:
        print("Invalid password")
    Stoda[name] = empa
    print(f"This is your account data: {Stoda}")

Webchecker()