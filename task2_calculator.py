"""
CODSOFT Python Internship - Task 2: Calculator
A simple calculator with basic arithmetic operations.
"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a / b

def modulus(a, b):
    if b == 0:
        return "Error: Division by zero is not allowed."
    return a % b

def power(a, b):
    return a ** b

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠  Invalid input. Please enter a valid number.")

def get_operation():
    operations = {
        '1': ('+', 'Addition'),
        '2': ('-', 'Subtraction'),
        '3': ('*', 'Multiplication'),
        '4': ('/', 'Division'),
        '5': ('%', 'Modulus'),
        '6': ('^', 'Power / Exponentiation'),
    }
    print("\n  ┌─────────────────────────────┐")
    print("  │     SELECT OPERATION        │")
    print("  ├─────────────────────────────┤")
    for key, (symbol, name) in operations.items():
        print(f"  │  [{key}]  {symbol:<4} {name:<21}│")
    print("  └─────────────────────────────┘")

    while True:
        choice = input("\n  Enter choice (1-6): ").strip()
        if choice in operations:
            return choice, operations[choice][0]
        print("  ⚠  Please choose a number between 1 and 6.")

def format_result(value):
    """Format result: show integer if whole number, else show float."""
    if isinstance(value, str):
        return value  # error message
    if value == int(value):
        return str(int(value))
    return f"{value:.6g}"

def calculator():
    print("\n" + "=" * 45)
    print("   ██████╗ █████╗ ██╗      ██████╗")
    print("  ██╔════╝██╔══██╗██║     ██╔════╝")
    print("  ██║     ███████║██║     ██║     ")
    print("  ██║     ██╔══██║██║     ██║     ")
    print("  ╚██████╗██║  ██║███████╗╚██████╗")
    print("   ╚═════╝╚═╝  ╚═╝╚══════╝ ╚═════╝")
    print("     CODSOFT Python Internship - Task 2")
    print("=" * 45)

    ops_map = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide,
        '%': modulus,
        '^': power,
    }

    history = []

    while True:
        print("\n  ┌─────────────────────────────┐")
        print("  │         MAIN MENU           │")
        print("  ├─────────────────────────────┤")
        print("  │  [1]  New Calculation        │")
        print("  │  [2]  View History           │")
        print("  │  [3]  Clear History          │")
        print("  │  [4]  Exit                   │")
        print("  └─────────────────────────────┘")
        menu = input("\n  Choose an option: ").strip()

        if menu == '1':
            print("\n" + "-" * 45)
            num1 = get_number("  Enter first number  : ")
            choice, symbol = get_operation()
            num2 = get_number("  Enter second number : ")

            func = ops_map[symbol]
            result = func(num1, num2)

            n1 = format_result(num1)
            n2 = format_result(num2)
            res = format_result(result)

            print("\n" + "-" * 45)
            if isinstance(result, str):
                print(f"  ⚠  {result}")
            else:
                expression = f"  {n1}  {symbol}  {n2}  =  {res}"
                print(f"  ✔  Result: {expression}")
                history.append(expression.strip())

            print("-" * 45)

        elif menu == '2':
            print("\n" + "-" * 45)
            if not history:
                print("  No calculations yet.")
            else:
                print("  Calculation History:")
                for i, entry in enumerate(history, 1):
                    print(f"  {i:>3}. {entry}")
            print("-" * 45)

        elif menu == '3':
            history.clear()
            print("\n  ✔  History cleared.")

        elif menu == '4':
            print("\n  Thanks for using the CODSOFT Calculator!")
            print("  Goodbye! 👋\n")
            break
        else:
            print("  ⚠  Invalid option. Please choose 1–4.")

if __name__ == "__main__":
    calculator()
