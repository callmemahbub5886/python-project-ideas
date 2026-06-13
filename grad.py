print("Student Grade Calculator")
print("Bangla")
print("English")
print("Math")
print("Science\n")

while True:
    bangla = int(input("Enter Bangla Mark Here : "))
    english = int(input("Enter english Mark Here : "))
    math = int(input("Enter math Mark Here : "))
    science = int(input("Enter science Mark Here : "))

    total_mark = bangla + english + math + science
    average_mark = total_mark / 5

    print(total_mark)
    print(average_mark)

    if average_mark >= 80 and average_mark <= 100:
        print("Your Grade Mark Is A+")
    elif average_mark >= 70 and average_mark <= 79:
        print("Your Grade Mark Is A")
    elif average_mark >= 60 and average_mark <= 69:
        print("Your Grade Mark Is A-")
    elif average_mark >= 50 and average_mark <= 59:
        print("Your Grade Mark Is B")
    elif average_mark >= 40 and average_mark <= 49:
        print("Your Grade Mark Is C")
    elif average_mark >= 33 and average_mark <= 39:
        print("Your Grade Mark Is D")
    elif average_mark >= 0 and average_mark <= 32:
        print("Your Grade Mark Is F")
    else:
        print("Invalid Grade")
