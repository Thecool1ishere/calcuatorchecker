#Print Input and more
# # print("Hello this is my first code in python")

# # a = "Keshav"

# # print(type(a))

# # a = None

# # print(type(a)) 

# # b = input("Enter Your Name: ")
# # print("Good morning", b)

# # c = 10

# # print(type(c))

# # c = 10.1

# # print(type(c))

# # c = True
# # c = False

# # print(type(c))

# # d = int(input("Enter a number I will add 10 : "))
# # print(type(d))
# # e = 10+d 
# # print(e)

# # f = str(1)
# # g = f+"10"
# # print(g)

# # h = int(1)                            
# # i = h+10
# # print(i)

# # j = input("Hi, what is your name?")
# # k = input("What year were you born?")
# # l = j + k
# # m = int(k)
# # n = 2025 - m
# # o = n -1

# # print("Your username is ", l, "and age is ", n, "OR ", o)

# # print(int(123 + 456))


#Operators:


# Arithmetic Operators:
# # a=20
# # b=10
# # print(a+b)
# # print(a-b)
# # print(a*b)
# # print(a/b)
# # print(a//b)
# # #The // always rounds down
# # print(a%b)
# # #Remainder of division is %
# # c=2
# # d=3
# # #Smaller nums
# # print(c**d)
# # #Exponents is **
# # #PEMDAS is always followed

# # #Add 3 to the cube of 4 and divide the result by 5 and round it off to the nearest intiger

# # e = 4
# # f = 3
# # g = 5

# # h = (e**f)
# # i = (h+3)
# # j = (i//g)
# # print(j)
# # #OR
# # k = ((e**f+3)//g)
# # print(k)
# # }

# #Relational/Comparison Opperator

# a=10
# b=10
# print(a==b)
# #Check if equal
# print(a!=b)
# #Check if not equal
# print(a>b)
# #Normal greater than less than
# print(a>=b)
# #Check if greater than or equal

#Add 77 to a(which stores 54) and find its remainder with 7 and check if that is equal to 4.

# a = 54
# b = 7
# d = 4
# g = 77

# f = a+g
# c = f%b
# e = c==d
# print(e)

#a = 64 , b=56 , add 16 to both of them , subtract them by 12 , multiply with 6 and find the remainders of the final outputs with 5, check if a is still greater

# a = 64
# b = 56
# c = a+16
# d = b+16
# e = c-12
# f = d-12
# g = e*6
# h = f*6
# i = g%5
# j = h%5
# k = i>j
# print(k)

# print(f"The value of a is {i} and value of b is {j}")


#Assignment Operators:

# b = 6 
# #assign value of b to 6
# b+= 5
# # b+5 (variable needs to be defined first)
# b -= 3
# b /= 3
# b *= 2
# b **= 3
# b %= 3
# b //= 3
 
#Only use 2 variables to do this task. Assign a value 78 to your variable b and 36 to c, then you divide both of them by 11, convert the remainder to integer and find exponential of both the results with 2, tell is c>=b or not

# b = 78
# c = 36
# b /= 11
# c /= 11
# b = int(b)
# c = int(c)
# b **= 2
# c **= 2
# print(c>=b)

#Logical Operators:

# a=6
# b=7
#c = 7
# print(a>5)
# print(b<6)
# #True or false
# print(a>5 and b<6)
# #check both conditions, if both satuisfy then true if not false (Example: 6>5 and 7<6 = false)
#print(a>5 or b<6)
# #check either of the conditions, if any one satuisfy then true if not false (Example: 6>5 or 7<6 = true) Also it wont check the second condition if first is true
# print(not c==7)
# print(c == 7)
## not is used to reverse the boolean value, if true then false and vice versa
# print((a>5) and (b<6) or (c==7))
#nested condition, if first is true then check the second condition, if second is true then true else false, if first is false then false

# We have three people Aman,Raina, Tinkle. All of them have $50 each now raina use $35 to purchase a teddy, Tinkle paid $23 to get a barbie, Aman has $45 because he lost $5. They want to buy a coffee machine worth $60 but to buy that each one of them has to contribute equally, will they be able to buy the machin, if they do how much remains with all three of them
# a = 50
# r = 50
# t = 50
# m = 60
# a -= 5
# r -= 35
# t -= 23
# m /= 3
# a>= m
# r>= m
# t>= m
# print(a>=m and r>=m and t>=m)
# print(a+r>=m or a+t>=m or r+t>=m)

#Bitwise Operators:

# #Maximum  of 8 bits can be used in bitwise operations, so 0-255 is the range of values
# print(2&1)
# # Binary values are used to perform bitwise operations, 0 is false and 1 is true 2 is 10 and 1 is 01, so 10&01 = 00 which is 0
# print(2|1)
# # 2 is 10 and 1 is 01, so 10|01 = 11 in binary which is 3 If one is true then 1 is returned, if both are true then 1 is returned, if both are false then 0 is returned
# print(4^2)
# # 2 is 10 and 1 is 01, so 10^01 = 11 in binary which is 3 If either of them is 0 theen 1 is returned, if both are 1 then 0 is returned
# print(~4)
# # ~ is used to reverse the bits, so 4 is 100, so ~4 = 011 which is -5 in decimal
# print(4<<2)
# # << is used to shift the bits to the left, so 4 is 100, so 4<<2 = 10000 which is 16 in decimal
# print(4>>2)
# # >> is used to shift the bits to the right, so 4 is 100, so 4>>2 = 1 which is 1 in decimal

#There are two variables A and B , A initially was 3 , B was 2. The exponential of B with A was found and B was multiplied with three XOR of A and B was found what is the final answer
# a = 3 
# b = 2
# a **= b
# b *= 3 
# print(a^b)

#Using the % and & opperation, tell me if a number is even or odd

# a = int(input("Enter a number and I will tell if it is even or odd: "))
# a = a&1
# if a == 0:
#     print("even")
# else:
#     print("odd")


#     a = int(input("Enter a number and I will tell if it is even or odd: "))
# a = a%2
# if a == 0:
#     print("even")
# else:
#     print("odd")

#Membership Operators:

# print('k' in "keshav")
# # #True if k is in keshav
# # #False if k is not in keshav
# print('k' not in "keshav")

#Identity Operators:
 
# a = "keshav"
# b = a
# #b referes to a, so they are same
# print(a is b)
# # #True if a and b are same (is is different from in)
# print(a is not b)
# # #True if a and b are not same (is is different from in)

#Swap two numbers without using a third variable
# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))
# a = a^b
# b = a^b
# a = a^b
# print(a)
# print(b)

# #A=5 B=7, find bitwise and for them and find not of B and then find bitwise or of not B and A
# a = 5
# b = 7
# e = ~b
# c = a|b
# d = e|a
# print(f"The bitwise and is {c} and bitwise and of not b and a is {d}")
# print(e)