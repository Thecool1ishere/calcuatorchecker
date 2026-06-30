import random

print("Welcome to Rock, Paper, Scissors!")

while True:
    user_choice = input("Enter your choice (rock, paper, scissors) or 'exit' to quit: ").lower()

    if user_choice == 'exit':
        break

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice. Please choose rock, paper, or scissors.")
        continue

    possible_actions = ["rock", "paper", "scissors"]
    computer_choice = random.choice(possible_actions)

    print(f"\nYou chose {user_choice}, computer chose {computer_choice}.\n")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif user_choice == "rock":
        if computer_choice == "scissors":
            print("Rock smashes scissors! You win!")
        else:
            print("Paper covers rock! You lose.")
    elif user_choice == "paper":
        if computer_choice == "rock":
            print("Paper covers rock! You win!")
        else:
            print("Scissors cuts paper! You lose.")
    elif user_choice == "scissors":
        if computer_choice == "paper":
            print("Scissors cuts paper! You win!")
        else:
            print("Rock smashes scissors! You lose.")

print("Thanks for playing!")