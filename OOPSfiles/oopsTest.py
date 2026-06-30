# list1 = [2,5,7,12,11]
# sum = 0
# for i in list1:
#     sum += i
# print(sum)
# sum/=len(list1)
# print(sum)

# tuple1 = (12,11,13,15,14)
# even = tuple(i for i in tuple1 if i%2==0)
# print(even)

# dict1 = {
#     "Student1" : 80,
#     "Student2" : 92,
#     "Student3" : 75
# }
# stud = 0
# highscore = 0
# for name, score in dict1.items():
#     if score > highscore:
#         highscore = score
#         stud = name

# print(stud)

# counter = 0

# while counter <= 50:
#     if counter%5 == 0 and counter%10 !=  0:
#         print(counter)
#     counter +=1

# class Rectangle:
#     def __init__(self,length,width):
#         self.length = length
#         self.width = width
#     def area(self):
#         return self.length * self.width
#     def perimeter(self):
#         return 2*(self.length + self.width)
    
# rect1 = Rectangle(length=10, width=5)
# area1 = rect1.area()
# per1 = rect1.perimeter()
# print(per1)
# print(area1)

# rect2 = Rectangle(length=14, width=18)
# area2 = rect1.area()
# per2 = rect1.perimeter()

# print(per2)
# print(area2)

# dict1 = {
#     "a": 10,
#     "b": 20,
#     "c": 30
# }

# dict2 = {
#     "b": 5,
#     "c": 15,
#     "d": 40
# }

# merge = dict1.copy()
# for i, val in dict2.items():
#     if i in merge:
#         merge[i] += val
#     else:
#         merge[i] = val
# print(merge)

# class BankAccount:
#     def __init__(self, inital_bal=0):
#         self.bal=inital_bal
#     def deposit(self, amount):
#         if amount > 0:
#             self.bal += amount
#             print(f"Deposit of{amount} and total is {self.bal}")
#         else:
#             print("Can't deposit negative")
#     def withdraw(self, amount):
#         if amount > 0:
#             if self.al >= amount:
#                 self.bal -= amount
#             print(f"Withdraw of{amount} and total is {self.bal}")
#         else:
#             print("Can't deposit negative")