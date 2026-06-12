def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error! Division by zero not allowed."
    return a / b

def calculator():
    try:
        num1 = float(input("Enter 1st number: "))
        num2 = float(input("Enter 2nd number: "))

        print("\nChoose Operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")

        choice = int(input("Enter choice (1-4): "))

        if choice == 1:
            print("Result:", addition(num1, num2))
        elif choice == 2:
            print("Result:", subtraction(num1, num2))
        elif choice == 3:
            print("Result:", multiplication(num1, num2))
        elif choice == 4:
            print("Result:", division(num1, num2))
        else:
            print("Invalid operation choice!")

    except ValueError:
        print("Invalid input! Please enter numeric values.")

calculator()
