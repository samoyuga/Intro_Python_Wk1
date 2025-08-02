def basic_calc():
    print("Welcome to the Basic Calculator!")
    print("Operations available: + (addition), - (subtraction), * (multiplication), / (division)")
    
    try:
        # Get user input
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        operation = input("Enter the operation (+, -, *, /): ")
        
        # Perform calculation based on operation
        if operation == '+':
            result = num1 + num2
            print(f"\n{num1} + {num2} = {result}")
        elif operation == '-':
            result = num1 - num2
            print(f"\n{num1} - {num2} = {result}")
        elif operation == '*':
            result = num1 * num2
            print(f"\n{num1} * {num2} = {result}")
        elif operation == '/':
            if num2 == 0:
                print("\nError: Division by zero is not allowed!")
            else:
                result = num1 / num2
                print(f"\n{num1} / {num2} = {result}")
        else:
            print("\nInvalid operation! Please choose from +, -, *, /")
    
    except ValueError:
        print("\nError: Please enter valid numbers!")
    
    # Ask if user wants to perform another calculation
    another_calculation = input("\nDo you want to perform another calculation? (yes/no): ").lower()
    if another_calculation == 'yes':
        basic_calc()
    else:
        print("\nThank you for using the Basic Calculator!")

# Start the calculator
basic_calc()