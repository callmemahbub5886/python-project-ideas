score = 0

print("Welcome to Python Quiz Game!")
print("----------------------------")

answer = input("1. What Is The Capital Of Bangladesh? ")

if answer.lower() == "dhaka":
    print("Correct")
    score += 1
else:
    print("Wrong")
    
answer = input("2. Which programming language are we learning?")

if answer.lower() == "python":
    print("Correct")
    score += 1
else:
    print("Wrong")
    
answer = input("3. What is 5 + 5?")

if answer == "10":
    print("Correct")
    score += 1
else:
    print("Wrong")


print("----------------------------")
print("Quiz Finished!")
print("Your Score:", score, "/ 3")