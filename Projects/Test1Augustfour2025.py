# 1.Take input of base and height of a triangle and print its area.   10

# Use appropriate data types and arithmetic operators.  
# Input:  
# Base = 5  
# Height = 3
# Output:  
# Area of triangle = 7.5
a = int(input("Base of Triangle: "))
b = int(input("Height of Triangle: "))
print(f"The area is {.5*a*b}.")
# 2. 

# Take a list of numbers and print the largest and smallest number from the list.     10
# Input:  
# List = [4, 2, 9, 7, 1, 6]
# Output:  
# Maximum = 9  
# Minimum = 1
list1 = [4,3,1,7,3,6,9,12,1]
print(f"This is the minimum of the list: {min(list1)}")
print(f"This is the maximum of the list: {max(list1)}")
# 3. 

# Store names and marks of students in a dictionary. Take a student's name as input and print their marks.      20
# Input:  
# Data = {'Alice': 85, 'Bob': 90, 'Charlie': 78}  
# Search = Bob
# Output:  
# Marks of Bob = 90
import random
dict1 = {

}
while True:
    marks = []
    a = input("Enter name: ")
    dict1[a] = marks
    grade = random.randint(1,100)
    marks.append(grade)
    b = input("Would you like to add more students? (yes/no): ")
    if b == "yes":
        continue
    elif b == "no":
        break
print(dict1)

# 4. 

# Take a list of integers and count how many are even and how many are odd.   20
# Input:  
# List = [1, 2, 3, 4, 5, 6, 7]
# Output:  
# Even = 3  
# Odd = 4
List1 = []
even = 0
odd = 0
while True:
    a = int(input("Enter the value: "))
    List1.append(a)
    b = input("Would you like to continue (yes/no): ")
    if b == "yes":
        continue
    elif b == "no":
        break
for i in List1:
    if i%2 == 0:
        even +=1
    else:
        odd += 1
if even > odd:
    print("There are more even numbers.")
elif odd > even:
    print("There are more odd numbers.")

# 5. Create a rock-paper-scissors game between user and computer. Keep track of scores, declare winner or loser when user quits.  40



# Accept user choice (rock/paper/scissors)

# Generate computer choice

# Determine round winner

# Track user wins, computer wins, and draws

# Show final result on exit
# Output:
# Round 1  
# You: rock  
# Computer: scissors  
# You win this round!

# Scoreboard:  
# You - 1 | Computer - 0 | Draws - 0

# Round 2  
# You: paper  
# Computer: paper  
# It's a draw!

# ...

# User quits.

# Final Score:  
# You - 3 | Computer - 2 | Draws - 1  
# Result: You Won the Game!

def rock_paper_scissors():
    win = 0
    lose = 0
    tie = 0
    while True:
        a = input("What would you like to choose (rock/paper/scissors): ")
        compchoices = ["rock", "paper", "scissors"]
        choice = random.choice(compchoices)
        print(f"You chose {a}")
        print(f"Computer chose {choice}")
        if a == choice:
            print("Tie") 
            tie +=1
        elif (a == "rock" and choice == "scissors") or (a == "paper" and choice == "rock") or (a == "scissors" and choice == "paper"):
            print ("You win")
            win +=1
        else:
            print("Computer Wins")
            lose +=1
        c = input("Would you like to play again? ")
        if c == "yes":
            continue
        elif c == "no":
            break
    print(f"You won {win} number of times, lost {lose} number of times, and tied {tie} number of times.")
rock_paper_scissors()