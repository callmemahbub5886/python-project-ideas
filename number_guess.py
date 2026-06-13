import random

secret_num = random.randint(1,100)

print("Welcome to Number Guessing Game!")
print("Guess a number between 1 and 100")

while True:
    guess = int(input("Enter your guess : "))
    
    if guess < secret_num:
        print("Too Low! Try Again")
    elif guess > secret_num:
        print("Too High! Try Again")
    else:
        print("🎉 Congratulations! You guessed the correct number.")
        break
        
        