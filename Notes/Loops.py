# #HOMEWORK : Using a single loop, use the stock data over 5 days : List1 = [100,112,88,103,110], to find out best time to buy sand sell without buying after selling the stock.
# List1 = [100,112,88,103,110]
# min = 2**31-1
# maxprofit = -2**31
# for i in List1:
#     if i < min:
#         min = i
#     a = i - min
#     if a > maxprofit:
#         maxprofit = a


# print(f"The greatest profit this week is {maxprofit}")
# print(f"The best time to buy is {min} and the best time to sell is {min + maxprofit} and the profit is {maxprofit}")
# #EXTRA LINE THAT SHOWS WHEN TO BUY AND SELL AND PROFIT

# #while loop runs forever if the condition is true, but for loop runs for a specific number of times
# n =  24

# while n%2 == 0:
#     print(n)
#     n /= 2
# while(True):
#     print("This will run foreve until broken")
#     break  # This will stop the loop, otherwise it will run forever

# a = 0
# while(True):
#     a +=1
#     print(a)
#     if a == 5:
#         break

#Using simple loops, find elements greater than 3

# list1 = [1,2,3,4,5]
# a = 3
# for i in list1:
#     if i > a:
#         print(i)

#Now print all even elements

# list1 = [1,2,3,4,5]
# for i in list1:
#     if i%2 == 0:
#         print(f"{i} is even")

#Now print all numbers with even indexes
# list1 = [1,2,3,4,5]
# for i in range(0,len(list1)):
#     if i%2 == 0:
#         print(f"{list1[i]} is in an even index in the list")          
#

#IT also works with tuples and (sets for certain operations)

#Disctionarys are different, they are not ordered, so you cannot use indexes. You can use keys to access values in a dictionary

# for i in randomdictionary.keys():
#     print(i)

# for i in randomdictionary.values():
#     print(i)

# for i,j in randomdictionary.items():
#     print(f"{i} : {j}")

#Use this dictionary to solve, use loops print values and keys aslo add prices and quantities of items in a grocery store and print the price and quantity of each item

# Inventory = {
#     'apple':{"price":200 , "quantity":300},
#     'banana':{"price":60,"quantity":400}
# }

# for i in Inventory.keys():
#     print(i)
# for i in Inventory.values():
#     print(i["price"])
# for i in Inventory.values():
#     print(i["quantity"])

# total_price = 0
# total_quantity = 0
# for i in Inventory.values():
#     total_price += i["price"]
#     total_quantity += i["quantity"]

# print(f"Total Price: {total_price}")
# print(f"Total Quantity: {total_quantity}")

#Pattern Printing


# for i in range(1, 9):
#     for j in range(1, 9):
#         print('😄',end=" ")
#     print()

# #OR
# print()

# for i in range(1, 9):
#     print('😄' * 8)

# extras = 1
# for i in range(0,4):
#     print('*' * extras)
#     extras += 1
    
# xtras = 3
# extra = 1
# for i in range(0,4):
#     print(' ' * xtras + "*" * extra)
#     xtras -= 1
#     extra +=1

# for i in range(4,0,-1):
#     print("*" * i )

# for i in range(4,0,-1):
#     print(" " * (4-i) + "*" * i)

# for i in range(1,15):
#     print(" " * (14-i) + "*" * (2*i-1))

