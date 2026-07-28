while True:
    print("============================")
    print("     SIMPLE CALCULATOR")
    print("============================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponentiation")
    print("7. Quit")

    choice = input("Select an operation (1-7): ")

    if choice == "7":
        print("Goodbye!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Error: Invalid choice. Please select 1-7.\n")
        continue

    a = float(input("Enter first number : "))
    b = float(input("Enter second number: "))

    if choice == "1":
        res = a + b
        print(f"Result: {a:g} + {b:g} = {res:g}\n")
    elif choice == "2":
        res = a - b
        print(f"Result: {a:g} - {b:g} = {res:g}\n")
    elif choice == "3":
        res = a * b
        print(f"Result: {a:g} * {b:g} = {res:g}\n")
    elif choice == "4":
        if b == 0:
            print("Error: Cannot divide by zero.\n")
        else:
            res = round(a / b, 2)
            print(f"Result: {a:g} / {b:g} = {res:g}\n")
    elif choice == "5":
        if b == 0:
            print("Error: Cannot divide by zero.\n")
        else:
            res = a % b
            print(f"Result: {a:g} % {b:g} = {res:g}\n")
    elif choice == "6":
        res = a ** b
        print(f"Result: {a:g} ** {b:g} = {res:g}\n")
