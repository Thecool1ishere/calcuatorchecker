#sets

set1 = {5,2,3,1,4,4}
set2 = set([1, 2, 3, 4, 5])
print(set1)
# ALWAYS arrange in ascending order
#It will not allow duplicates
#You can't use indexes to access elements
set1.add(6)
set1.remove(1)
set1.discard(2)
set1.update([7, 8, 9])
print(set1)
#Discard will not give an error if the element is not present
#set1.clear()

set1 = {"Apple", "Banana", "Orange", "Cherry"}
set2 = {"Watermelon", "Orange" "Cherry"}

print(set1.union(set2))
#With lists, it will not remove duplicates and will repeat them
#You has a grocery list of list1 and bought  list2. Using set, find the correct items and wrong items you bought
list1 = ["Milk","Sugar","Wheat Flour","Rice"] 
list2 = ["Milk","Sugar","Oat Flour"]
set1 = set(list1)
set2 = set(list2)
set3 = set1.difference(set2)
set4 = set2.difference(set1)
print(set4,"is the mixed up item and", set3, "is the forgotten items")

print(set1.intersection(set2))

#Superset and Subset
# A superset is a set that contains all elements of another set
# A subset is a set whose elements are all contained within another set
set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5}

print(set1.issuperset(set2))  
print(set2.issubset(set1))
print(set1.isdisjoint(set2))

#In a school 20 students opted for only French , 15 opted for only German , students who opted both are 8, what is the total number of students(35-8)

French_students = {1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20}
German_students = {1,2,3,4,5,6,7,8,21,22,23,24,25,26,27}

e = input("Which students applied for french? ")
f = input("Which students applied for german? ")
e = e.split(",")
f = f.split(",")
e = set(e)
f = set(f)
print(f"There are {len(f.union(e))} students in total")

#In a school 30 students opted for only French , 21 opted for only German, total number of students is 45. How many students opted for both?
French_students = {1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30}
German_students = {31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51}
total_students = 45

a = total_students - len(French_students) - len(German_students)

a *=(-1)
print(f"{a} students opted for both")

