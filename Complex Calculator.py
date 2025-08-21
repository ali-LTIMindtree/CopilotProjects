# Simple Calculator


# add a power operation to the calculator (x raised to the power of y)

# add a square root operation to the calculator
# add a modulus operation to the calculator 
# add a factorial operation to the calculator
# add a logarithm operation to the calculator
import math

def power(x, y):
    return x ** y

def sqrt(x):
    return math.sqrt(x)

def modulus(x, y):
    return x % y

def factorial(x):
    if x < 0:
        return "Error: Negative input"
    return math.factorial(int(x))

def logarithm(x, base=math.e):
    if x <= 0:
        return "Error: Non-positive input"
    return math.log(x, base)

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

if __name__ == "__main__":
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Square Root")
    print("7. Modulus")
    print("8. Factorial")
    print("9. Logarithm")

    choice = input("Enter choice (1/2/3/4/5/6/7/8/9): ")

    num1 = float(input("Enter first number (or only number for sqrt,factorial,logarithm): "))
    num2 = float(input("Enter second number (or put 0 if doing sqrt,factorial,logarithm): "))

    if choice == '1':
        print("Result:", add(num1, num2))
    elif choice == '2':
        print("Result:", subtract(num1, num2))
    elif choice == '3':
        print("Result:", multiply(num1, num2))
    elif choice == '4':
        print("Result:", divide(num1, num2))
    elif choice == '5':
        print("Result:", power(num1, num2))
    elif choice == '6':
        print("Result:", sqrt(num1))
    elif choice == '7':
        print("Result:", modulus(num1, num2))
    elif choice == '8':
        print("Result:", factorial(num1))
    elif choice == '9':
        print("Result:", logarithm(num1))
    else:
        print("Invalid input")