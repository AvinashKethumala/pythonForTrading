try:
    a = int(input("Enter first number : "))
    b = int(input("Enter second number : "))
    # print("Value : ", a/b)
    result = a/b

except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Enter valid input")
else:
    print(f'Result : {result}')
finally:
    print("Code executed")