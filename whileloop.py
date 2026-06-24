while True:

    num1 = int(input("Enter Number 1: "))
    num2 = int(input("Enter Number 2: "))

    choice = input("Enter option (1,2,3,4,exit): ")

    if choice == "1":
        print("Addition:", num1 + num2)

    elif choice == "2":
        print("Subtraction:", num1 - num2)

    elif choice == "3":
        print("Division:", num1 / num2)

    elif choice == "4":
        print("Modulus:", num1 % num2)

    elif choice == "exit":
        print("exit")
        break

    else:
        print("Invalid Choice")