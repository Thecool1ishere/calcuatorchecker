import random
a = {

}  

players = int(input("No of players: "))
for i in range(players):
    d = input(f"Enter name for Player {i+1}: ")
    score = 0
    print(f"{d}'s turn")
    for f in range(3):
        g = int(input("Enter a number between 1 - 5 , you will have 3 rounds:  "))
        h = random.randint(1,5)
        if g == h:
            print("Nice job! You got it correct")
            score += 1
        else:
            print(f"Sorry, the number is {h}")
    a[d] = score

i = max(a.values())
for j in a:
    if a[j] == i:
        print(f"Winner: {j} with {i} points")
