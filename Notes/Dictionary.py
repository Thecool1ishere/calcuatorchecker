# # # dictionary = {
# # #     "Name": "Keshav",
# # #     "Age": 13,
# # # }
# # # print(dictionary)

# # # dictionary2 = {
# # #     "Name": ["Keshav", "Kumar"],
# # #     "Age": (13, 12, 11, 12)
# # # }
# # # print(dictionary2)

# # # days = {
# # #     0: "monday",
# # #     1: "tuesday",  
# # #     2: "wednesday",
# # #     3: "thursday",
# # #     4: "friday",
# # # }   

# # # print(days[0])  # Accessing value using key

# # # Using list1 = [100,145,108,123,120] as list of stock prices over 5 days(monday to friday, use dictionary to store the prices) and list best time to buy and sell the stock

# # # stock_prices = [100, 145, 108, 123, 120]
# # # a = max(stock_prices)
# # # b = min(stock_prices)
# # # index_a = stock_prices.index(a)
# # # index_b = stock_prices.index(b)
# # # days = {
# # #     0: "monday",
# # #     1: "tuesday",  
# # #     2: "wednesday",
# # #     3: "thursday",
# # #     4: "friday",
# # # }   
# # # print(f"The best time to buy is {days[index_b]} and the best time to sell the stock is {days}")

# # # print(tuple(list1))
# # # print(list(mytuple1))
# # # print(list(dictionary1))

# # # dictionary1 = {
# # #     "Name": ["Keshav", "Madhav", "Raghav"],
# # #     "Age": [13, 11, 11],
# # #     "RollNo": [12, 24, 36]
# # # }
# # # print(list(dictionary1))
# # # print(dictionary1.values())

# # # dictionary1["Grade"] = ["A", "B", "C"]  
# # # dictionary1["Name"] = ["Keshav"]
# # # dictionary1["Name"].append("Kumar")
# # # print(dictionary1)
# # # dictionary1.pop("Age")
# # # print(dictionary1)
# # # dictionary1.popitem()
# # # print(dictionary1)

# # # This is a list of stock of 5 different grocery items in department store stock= ["100","30","78","140","120"] items=["rice","wheat","Moong dal","Sugar","Salt"]

# # stock = [100, 30, 78, 140, 120]
# # items = ["rice", "wheat", "moong dal", "sugar", "salt"]

# # dictionary2 = {
# #     items[0]: stock[0],
# #     items[1]: stock[1],
# #     items[2]: stock[2],
# #     items[3]: stock[3],
# #     items[4]: stock[4],
# # }


# # a = input("Enter the item you want to check: ")

# # if a == "Rice":
# #     print("The stock of rice is", dictionary2["rice"])
# # elif a == "Wheat":
# #     print("The stock of wheat is", dictionary2["wheat"])
# # elif a == "Moong dal":
# #     print("The stock of Moong dal is", dictionary2["moong dal"])
# # elif a == "Sugar":
# #     print("The stock of Sugar is", dictionary2["sugar"])
# # elif a == "Salt":
# #     print("The stock of Salt is", dictionary2["salt"])

# # dictionary2.keys()
# # dictionary2.values()
# # dictionary2.items()
# # dictionary2.get("rice")
# # dictionary2.pop("rice")  
# # dictionary2.popitem()
# # dictionary2.clear()
# # dictionary2.copy()
# # dictionary12 = 

# # }
# # print(type(dictionary2))
 
# stock = [100, 30, 78, 140, 120]
# items = ["rice", "wheat", "moong dal", "sugar", "salt"]

# # Use dictionary.items and simple loops and without loops  to print if the stoick is over 150(then it is sufficient) or less than 150(then it is low) and how much more stock is needed to fulfill 150 or more stock


# dictionary13 = {
#     items[0]: stock[0],
#     items[1]: stock[1],
#     items[2]: stock[2],
#     items[3]: stock[3],
#     items[4]: stock[4],
# }

# if "rice"
# >= 150:
#     print("Stock for rice is okay for right now")
# elif "rice" < 150:
#     a = 150 - stock[0]
#     print(f"Stock for rice is low, please order {a} more")
# elif "wheat" >= 150:
#     print("Stock for wheat is okay for right now")
# elif "wheat" < 150:
#     b = 150 - stock[1]
#     print(f"Stock for wheat is low, please order {b} more")