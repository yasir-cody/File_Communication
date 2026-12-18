import calc



user_number1 = int(input("Enter a number: "))
user_number2 = int(input("Enter on more number: "))


user_choice = input("Choose the calculation of (*) or (/): ")


if user_choice == '*':
    result = round(calc.multiply(user_number1, user_number2))
    print(f"Result: {result}")

elif user_choice == '/':
    result = round(calc.divide(user_number1, user_number2))
    print(f"Result: {result}")

else:
    print("Please choose the calculation of (*) or (/)")
