def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! zero is not divisible"
    return x / y

def power(x, y):
    return x ** y

def modulus(x, y):
    if y == 0:
        return "Error! zero is not divisible"
    return x % y
OPERATIONS = {
    '1': ('+', add),
    '2': ('-', subtract),
    '3': ('*', multiply),
    '4': ('/', divide),
    '5': ('^', power),
    '6': ('%', modulus),
}

def calculator():
    print("=== Calculator ===")
    while True:
        print("\nchoose-option:")
        print("1. Addition (Add +)")
        print("2. Substraction (Subtract -)")
        print("3. Multiplication (Multiply *)")
        print("4. Dividend (Divide /)")
        print("5. Power (^)")
        print("6. Remainder (Modulus %)")
        print("0. Enter this Choice to exit (Exit)")

        choice = input("\nenter your calculation type (0-6): ").strip()

        if choice == '0':
            print("Thank for using this calculator!")
            break

        if choice not in OPERATIONS:
            print("Wrong option")
            continue

        try:
            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))
        except ValueError:
            print("Invalid input!")
            continue

        symbol, func = OPERATIONS[choice]
        result = func(num1, num2)
        print(f"\nResult: {num1} {symbol} {num2} = {result}")

if __name__ == "__main__":
    calculator()
