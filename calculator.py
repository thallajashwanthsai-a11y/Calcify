
import math

# Addition
def add(a, b):
    return a + b


# Subtraction
def subtract(a, b):
    return a - b


# Multiplication
def multiply(a, b):
    return a * b


# Division
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


# Power
def power(a, b):
    return a ** b


# Modulus
def modulus(a, b):
    if b == 0:
        return "Cannot calculate modulus with zero"
    return a % b


# Square Root
def square_root(a):
    if a < 0:
        return "Cannot calculate square root of a negative number"
    return math.sqrt(a)


# Percentage
def percentage(a, b):
    return (a / 100) * b


# Main Calculator
print("================================")
print("       Welcome to Calcify!")
print("================================")

while True:

    # Input validation
    while True:
        try:
            num1 = float(input("\nEnter first number: "))
            num2 = float(input("Enter second number: "))
            break

        except ValueError:
            print("Invalid input! Please enter numbers only.")

    # Operation menu
    print("\nChoose an operation:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Modulus")
    print("7. Square Root (first number)")
    print("8. Percentage (first number % of second number)")

    # Operation validation
    while True:
        choice = input("\nEnter your choice (1-8): ")

        if choice in ["1", "2", "3", "4", "5", "6", "7", "8"]:
            break
        else:
            print("Invalid choice! Please select between 1 and 8.")

    # Perform calculation
    if choice == "1":
        result = add(num1, num2)

    elif choice == "2":
        result = subtract(num1, num2)

    elif choice == "3":
        result = multiply(num1, num2)

    elif choice == "4":
        result = divide(num1, num2)

    elif choice == "5":
        result = power(num1, num2)

    elif choice == "6":
        result = modulus(num1, num2)

    elif choice == "7":
        result = square_root(num1)

    elif choice == "8":
        result = percentage(num1, num2)

    print("\nResult:", result)

    # Repeat calculation
    again = input("\nDo you want to calculate again? (yes/no): ")

    if again.lower() == "no":
        print("\nThank you for using Calcify!")
        print("================================")
        break
