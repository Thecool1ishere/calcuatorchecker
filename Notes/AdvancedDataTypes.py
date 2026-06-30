# # # # #Lists [python array]

# # mylist = [1,2,3,4,5]
# # mylist = ["1","2","3","4","5"]
# # mylist = [True, False, True, False]
# # mylist = [None, True, False, None]
# # mylist = [1,2,3,4,5, True, False,None, True, "Keshav", 1.5]
# # list1 = [1,2,3,4,5]
# # print(mylist)

# # # # #Indexes
# # # # # print(mylist[-2])
# # # # # print(mylist[-1])
# # # # # print(mylist[0])
# # # # # print(mylist[1])
# # # # # print(mylist[0:7])

# # # # #Slicing
# # # # # print(mylist[1:9:2])
# # # # # print(mylist[::-1])
# # # # #This flips the  list backwards

# # # # # list2 = list1[::-1]

# # # # # print(list1+list2)
# # # # # print(list1*list2)
# # # # #How to multiply a list by another list? 
# # # # # print(list1*2)
# # # # #Repeat the list 2 times

# # # # #Inbuilt methods in Lists
# # # # # mylist.append(6)
# # # # # print(mylist)
# # # # # mylist.extend([7, 8])
# # # # # mylist.insert(10,1000000)
# # # # # print(mylist)

# # # list1 = [4,8,11,13]
# # # list2 = (list1[::2])
# # # list3 = (list1[1::2])
# # # a = list2[1]-list2[0]
# # # b = list3[1]-list3[0]
# # # list2.insert(1,a)
# # # list3.insert(1,b)
# # # print(f"{list2} is the first list and {list3} is the second list")
# # # mylist.pop(3)
# # # print(mylist)
# # # mylist.remove(True)
# # # print(mylist)
# # # print(3 in mylist)
# # # mylist.clear()
# # # print(mylist)
# # # print(mylist.index(3))
# # # print(mylist.count(True))

# # #Sorting
# # mylist = [1,2,3,4,5,6,7,8,9,10]

# # mylist = mylist.sort()
# # mylist = mylist.sort(reverse=True)
# # print(mylist)

# #Create a list [1,2,2,3,3,3] Find mode using operators and if else statements
# # list = [1,2,2,3,3,3]
# # a = list.count(1)
# # b = list.count(2)
# # c = list.count(3)

# # print(1*(a > b and a > c) or 2*(b > a and b > c) or 3*(c > a and c > b))

# # print(f"1 is mode if this is true : {a > b and a > c}")
# # print(f"2 is mode if this is true : {b > a and b > c}")
# # print(f"3 is mode if this is true : {c > a and c > b}")

# # if a > b and a > c:
# #     print("1 is the mode")
# # if b > a and b > c:
# #     print("2 is the mode")
# # if c > a and c > b:
# #     print("3 is the mode")

# # print(len(mylist))
# # print(min(mylist))
# # print(max(mylist))
# # print(sum(mylist))
# # print(ennumerate(mylist))
# # print(all(mylist))
# # print(any(mylist))
# # print(map(function1, mylist))
# # print(filter(function1, mylist))
# # mylist1 = mylist.copy()
# # mylist1[0] = 3
# # print(mylist1)

# #When should I sell a stock if this is the list of prices and when should I buy a stock to make the most profit.
# # list1 = [100,145,108,123,120]
# # print(f"Sell at {max(list1)}")
# # print(f"Buy at {min(list1)}")

# # Tuples:

# mytuple = (1,2,3,4,5, "huge", True, None, 5.88)
# print(mytuple)
# # mytuple[0] = 1
# # print(mytuple)
# #You cannot change the value of a tuple
# # print(mytuple[0:2:5])
# # print(mytuple[1])
# # print(len(mytuple))
# # print(mytuple.count("huge"))
# # print(mytuple.index(2))

# #Tuple unpacking/packing
# #Packing means putting values in a tuple
# #Unpacking means taking values out of a tuple
# mytuple = (1,2,3,4,5)
# a, b, c, d, e = mytuple
# print(a,b,c,d)

# nested_tuple = (1,2,3,(4,5),6)  
# nested_list = [1,2,3,[4,5],6]
# print(nested_tuple)
# print(nested_list) 