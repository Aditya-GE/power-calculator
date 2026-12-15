def add(a ,b):
    return a + b


def subtract(a, b):
    return a - b

   
def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ZeroDivisionError()
    return a / b

try: 

    op = input("Enter operator (+, -, *, /): ").strip()
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    ops = {"+": add, "-": subtract, "*": multiply, "/": divide}
    if op not in ops:
        print("Invalid operator")
    else:
        print("Result:", ops[op](a, b))

except ZeroDivisionError: