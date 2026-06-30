# number = int(input("Enter a number: "))

# if number%2 == 0:
#     print(f"{number} is even.")
# else:
#     print(f"{number} is odd.")

# check = input("Is a VIP member? (yes/no): ")
# amount = 100
# discount = 0.1

# if check == "yes":
#     discount = 0.15

# print("Final amount after discount:",amount * (1 - discount))

#a = 10 , b = 7 , c= 17, Using if else statements, find the largest number number among them
# a = 10
# b = 7
# c = 17
# if a > b and a > c:
#     print(a, "is the largest number out of", a, b, c)
# elif b > a and b > c:
#     print(b, "is the largest number out of", a, b, c)
# else:
#     print(c, "is the largest number out of ", a, b, c)

# a = int(input("What is the student's Grade (0-100): "))
# if a >= 97:
#     print("A+")
# elif  97 > a >= 89 :
#     (print("A"))
# elif 89 > a >= 80:
#     print("B")
# elif 80 > a >= 75:
#     print("C")
# else:
#     print("F")



dictionary_of_emails = {
    "Keshav": "bestperson2323@gmail.com",
    "Vijeta": "bestperson23@gmail.com",
    "Aryan": "aryanm3124@gmail.com",
    "Manas": "Manas.Kinge28@gmail.com",
    "Mohit": "Mohit.Juneja@gmail.com",
}

Password = input("Please enter your password: ")
if Password in dictionary_of_emails.keys():
    email_check = input("Please enter your email: ")  
    if dictionary_of_emails[Password] == email_check:
        print("Thank you for coming back to our website.")
    else:
        print("The email you entered isn't correct. Please retry or sign up")
else:
    print("The password you entered isn't correct. Please retry or sign up")