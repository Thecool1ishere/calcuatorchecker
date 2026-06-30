# # #multiline string

# # multiline_string = """
# # This is a multiline string.
# # It spans multiple lines.
# # """
# # multiline_string2 = "This is another\nmultiline string."
# # print(multiline_string)
# # # print(multiline_string2)

# # a = "Alphabet"

# # # print(a[0])  # First character
# # # print(a[1])  # Second character
# # # print(a[2:5])  #pha
# # # print(a[0:7:-1])  ## 
# # # print(a[-1::]) #t
# # # print(a[0:9:2])
# # # # print(a[::-1])  # Reverse the string
# # # a = a.replace("A", "*")  
# # # print(a)  # Original string remains unchanged
# # # #Immutable strings

# # a.upper()  # Convert to uppercase
# # a.lower()  # Convert to lowercase
# # a.capitalize()  # Capitalize the first letter
# # a.title()  # Capitalize the first letter of each word
# # a.rstrip()  # Remove leading and trailing whitespace
# # a.lstrip()  # Remove leading whitespace
# # "c" in a  # Check if 'c' is in the string
# # a.startswith("A")  # Check if the string starts with 'A'
# # a.endswith("t")  # Check if the string ends with 't'
# # a.find("l")  # Find the index of the first occurrence of 'l'
# # a.find("z")  # Returns -1 if 'z' is not found
# # a.count("a")  # Count occurrences of 'a'

# # list1 = list(a)  # Convert string to list of characters
# # list2 = a.split("b")  # Split string by 'b'
# # print(list1)
# # print(list2)  
# # a = len(a) 

# # password = str(input("Enter your password: "))
# # length = len(password)
# # print("*" * length)


# #Use a loop and print *s for length in users password input.
# a = input("Hello! Welcome to our website. Please enter your password: ")
# print("*" * len(a))
# c = input("Would you like to see your password? (yes/no): ")
# while c == "yes" or "no":
#     if c == "yes":
#        print(a)
#        break
#     elif c == "no":
#         print("Okay, enjoy the website")
#         break
#     else:
#         c = input("Would you like to see your password? (yes/no): ")
#         continue

# string = ("1234a")
# print(string.isdigit())
# print(string.isalpha())
# print(string.isalnum())
# print(string.isupper())
# print(string.islower())   
# print(string.isidentifier())
uppercase = 0
lowercase = 0
symbol = 0
number = 0
eightlong = 0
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
else:
    print("Invalid password")

    