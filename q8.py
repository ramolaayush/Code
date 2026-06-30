try:
    a = int(input("Enter the number :" ))
    b = int(input("Enter the number2 :" ))
    print("result", a/b)
except ZeroDivisionError:
    print("Cannot divide by zero")
