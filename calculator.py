print("Simple Calculator")

while True:
    operator = input("Enter your operator here: ")
    num1 = float(input("Enter your first number : "))
    num2 = float(input("Enter your first number : "))

    if operator == "+":
        print("Your select plus operator")
        sum = num1 + num2
        print("The Result Is = ", sum)
    elif operator == "-":
        print("Your select minus operator")
        sub = num1 - num2
        print("The Result Is = ", sub)
    elif operator == "*":
        print("Your select multiplication operator")
        multi = num1 * num2
        print("The Result Is = ", multi)
    elif operator == "/":
        print("Your select Division operator")
        div = num1 / num2
        print("The Result Is = ", div)
    else:
        print("Invalid operator select")
        break
