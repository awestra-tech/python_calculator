con = True
while (con):
    number1 = float(input("Enter the first number: "))
    operator = input("Enter the operator (+, -, *, /): ")
    number2 = float(input("Enter the second number: "))

    if operator == '+':
        result = number1 + number2
    elif operator == '-':
        result = number1 - number2
    elif operator == '*':
        result = number1 * number2
    elif operator == '/':
        if number2 != 0:
            result = number1 / number2
        else:
            result = "Error: Division by zero is not allowed."
    else:
        result = "Error: Invalid operator."

    print(f"Result: {result}")
    con = bool(input("Do you want to perform another calculation? (yes/no): ").lower() == 'yes')