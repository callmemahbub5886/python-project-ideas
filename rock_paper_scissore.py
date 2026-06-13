import random

print("Rock, Paper, Scissors Game")
print("--------------------------")

choices = ["rock", "paper", "scissors"]

user_choice = input("Enter rock, paper, or scissors: ").lower()

computer_choice = random.choice(choices)

print("Computer Chose: ", computer_choice)


if user_choice == computer_choice:
    print("It's a Draw")

elif (
    (user_choice == "rock" and computer_choice == "scissor")
    or (user_choice == "paper" and computer_choice == "rock")
    or (user_choice == "scissor" and computer_choice == "paper")
):
    print("You Win")

elif user_choice == choices:
    print("Computer Win")
else:
    print("Invalid Input")
