# ==========================================
# FUNCTION CALCULATOR
# ==========================================

# ---------- PART 1: four functions ----------
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

# ---------- MAIN PROGRAM (given to you) ----------
print("FUNCTION CALCULATOR")

# ---------- PART 2, 3 and 4: input, choose, errors ----------
try:
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    operation = input("Enter the operation (add, subtract, multiply, divide): ").strip().lower()

    if operation == "add":
        print(add(num1, num2))
    elif operation == "subtract":
        print(subtract(num1, num2))
    elif operation == "multiply":
        print(multiply(num1, num2))
    elif operation == "divide":
        print(divide(num1, num2))
    else:
        print("Unknown operation.")
except ValueError:
    print("Please enter valid numbers.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
finally:
    print("Thank you for using the Function Calculator!")
