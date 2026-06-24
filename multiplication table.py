
while True:
    
    print("1.Addition") 
    print("2.subtraction")    
    print("3.division")
    print("4. modulus" )
    print( "5.multiply" )
    print( "6.exit")
    choice = input("enter the option 1/2/3/4/5/6: ")
    
    num1 = int(input("enter the number1:"))
    num2 = int(input("enter the number2:"))

    if choice == "1":
        print("ADDITION:", num1 + num2)
    elif choice == "2":
        print("SUBTRACTION:", num1 - num2)
    elif choice == "3":
        print("DIVISION:", num1 / num2)
    elif choice == "4":
        print("MODULUS:", num1 % num2)
    elif choice == "5":
        print("multiply:", num1 * num2)
    elif choice == "6":
        print("exit")
        break        
    else:
        print("error")