def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return None
    return a / b


def modulo(a, b):
    if b == 0:
        return None
    return a % b


def power(base, exp=2):
    return base ** exp


def format_number(x):
    if x == int(x):
        return int(x)
    return x


print("========================================")
print("  ENTERPRISE MODULAR UTILITY CALCULATOR")
print("========================================")

history = []

while True:
    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Modulus / Remainder (%)")
    print("6. Power / Exponentiation (Default: Square)")
    print("7. View Calculation History")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ").strip()

    if choice == "8":
        print("Exiting Utility Calculator. Goodbye!")
        break
    elif choice == "7":
        print("\n--- Calculation History ---")
        if len(history) == 0:
            print("No calculations performed yet.")
        else:
            for item in history:
                print(item)
    elif choice in ("1", "2", "3", "4", "5"):
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        fa = format_number(a)
        fb = format_number(b)

        if choice == "1":
            res = format_number(add(a, b))
            record = f"{fa} + {fb} = {res}"
            history.append(record)
            print(f"[RESULT] {record}")
        elif choice == "2":
            res = format_number(subtract(a, b))
            record = f"{fa} - {fb} = {res}"
            history.append(record)
            print(f"[RESULT] {record}")
        elif choice == "3":
            res = format_number(multiply(a, b))
            record = f"{fa} * {fb} = {res}"
            history.append(record)
            print(f"[RESULT] {record}")
        elif choice == "4":
            raw = divide(a, b)
            if raw is None:
                print("[ERROR] Cannot divide by zero.")
            else:
                res = format_number(raw)
                record = f"{fa} / {fb} = {res}"
                history.append(record)
                print(f"[RESULT] {record}")
        elif choice == "5":
            raw = modulo(a, b)
            if raw is None:
                print("[ERROR] Cannot calculate modulus by zero.")
            else:
                res = format_number(raw)
                record = f"{fa} % {fb} = {res}"
                history.append(record)
                print(f"[RESULT] {record}")
    elif choice == "6":
        base = float(input("Enter base number: "))
        exp_text = input("Enter exponent (press Enter for default 2): ").strip()
        fbase = format_number(base)

        if exp_text == "":
            res = format_number(power(base))
            record = f"{fbase} ** 2 = {res}"
        else:
            exp = float(exp_text)
            fexp = format_number(exp)
            res = format_number(power(base, exp))
            record = f"{fbase} ** {fexp} = {res}"

        history.append(record)
        print(f"[RESULT] {record}")
    else:
        print("[ERROR] Invalid choice. Please enter a number between 1 and 8.")
