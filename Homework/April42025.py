# # # 1. **Arithmetic Operators (+, -, *, /, %, //,
# # # You are developing a billing system for a grocery store.
# # # If a customer buys 7 apples at ₹12 each and 5 bananas at ₹8 each, and a flat discount of ₹20 is applied on the total bill, calculate the final amount to be paid.
# # # (Hint: Use +, *, - operators)

# # a= 12*7
# # b= 8*5
# # c= a+b
# # d= c-20
# # print(d)

# # # An online bookstore offers free shipping if the order amount is ₹500 or more.
# # # Write a condition to check whether the user qualifies for free shipping based on their cart total.
# # # (Hint: Use >= comparison)

# # a = int(input("Money total for bill "))
# # a >= 500
# # if a >= 500:
# #     print("You qualify for free shipping ")
# # else:
# #     print("You do not qualify for free shipping ")

# # You're building a car rental app.A customer can rent a car if they have a valid driver's license are above 18 years old. Write the logic to check eligibility.(Hint: Use and operator)


# # a = input("Do you have a valid driver's license? (yes/no): ")
# # b = int(input("Enter your age: "))
# # if a == "yes" and b >= 18:
# #     print("You are eligible to rent a car.")
# # else:
# #     print("You are not eligible to rent a car.")

# # You are controlling smart home devices.
# # Each device (light, fan, heater) is represented using bits in a single number.
# # Suppose:
# # Light = 1st bit (1)
# # Fan = 2nd bit (2)
# # Heater = 3rd bit (4)
# # If the value 5 is received from the server, figure out which devices are ON (hint: 5 = 101 in binary).
# # (Hint: Use & bitwise operator to check individual bits

# # a = int(input("Enter the value from the server: "))
# # b = 1
# # c = 2
# # d = 4
# # e = a & b
# # f = a & c
# # g = a & d
# # if e == 1:
# #     print("Light is ON")
# # else: 
# #     print("Light is OFF")
# # if f == 2:
# #     print("Fan is ON")
# # else: 
# #     print("Fan is OFF")
# # if g == 4:  
# #     print("Heater is ON")
# # else: 
# #     print("Heater is OFF")

# # You are building a movie ticket booking site.Check if the movie "Inception" is available in the list of currently running shows before proceeding to book a ticket.(Hint: Use in operator)

# # movies = ["Inception", "Titanic", "Avatar", "The Dark Knight", "Interstellar"]
# # a = input("Enter the movie name you want to check: ")
# # if a in movies:
# #     print("The movie is available for booking.")
# # else:
# #     print("The movie is not available for booking.")

# # In an e-commerce application, you want to ensure that two cart objects belong to different users (i.e., they are not the same object in memory).Write a check to confirm this.

# a = [1, 2, 3]
# b = [1, 2, 3]  
# if a == b:
#     print("The cart objects belong to the same user.")
# else:
#     print("The cart objects belong to different users.")
