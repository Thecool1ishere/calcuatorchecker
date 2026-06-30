
# items = ['apple', 'banana', 'milk']
# prices = {
#     'apple': 30,
#     'banana': 10,
#     'milk': 50
#     }

# total_bill = sum(prices[item] for item in items)
# print("Total bill is: ", total_bill)


# grades = {'Alice': [85, 90, 88], 'Bob': [70, 78, 80], 'Charlie': [95, 92, 96]}
# for student, scores in grades.items():
#     score1 = sum(scores) / len(scores)
#     print(f"{student}'s average score: {score1}")


# amount = {
#     'apple': 10, 
#     'banana': 5,
#     'milk': 8
#     }
# sold_items = ['apple', 'banana', 'apple', 'milk']
# for item in sold_items:
#     if item in amount and amount[item] > 0:
#         amount[item] -= 1
# print("Updated quantities:", amount)

# #Use dictionary.items and simple loops and without loops  to print if the stoick is over 150(then it is sufficient) or less than 150(then it is low) and how much more stock is needed to fulfill 150 or more stock
# stock = [100, 30, 78, 140, 120]
# items = ["rice", "wheat", "moong dal", "sugar", "salt"]

# dictionary1 = {
#     items[0]: stock[0],
#     items[1]: stock[1],
#     items[2]: stock[2],
#     items[3]: stock[3],
#     items[4]: stock[4],
# }

# for item, stock1 in dictionary1.items():
#     if stock1 >= 150:
#         print(f"The stock of {item} is sufficient")
#     else: 
#         print(f"You need {150 - stock1} more of {item} to be sufficient in stock.")


# #Inventory = {'apple':{"price":200 , "quantity":300},'banana':{"price":60,"quantity":400} } First ask the user to enter the specific item name and if they want to know the price, quantitiy, or both. Use simple loops and nested/ regular  dictionaries.

# Inventory = {
#     'apple':{"price":200 , "quantity":300},
#     'banana':{"price":60,"quantity":400}
# }

# a = input("Which items do you want to know about? (apple/banana):")
# b = input("Would you like to know price, quantity, or both? (price/quantity/both): ")

# if a in Inventory:
#     if b == "price":
#         print(f"The price of {a} is {Inventory[a]['price']}")
#     elif b == "quantity":
#         print(f"The quantity of {a} is {Inventory[a]["quantity"]}")
#     elif b == "both":
#         print(f"The price/quantity of {a} is {Inventory[a]}")
# else:
#     print("Item not found in inventory")