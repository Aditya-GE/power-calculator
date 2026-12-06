# using a try and except
try:
    number = int(input("Enter a number: "))
    print("The number enterd is", number)
#using value error
except ValueError as ex:
    print("exception:", ex)

try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print("Result is:", result)
except ZeroDivisionError:
    print("division by zero is error ! !")
except ValueError:
    print("please enter valid whole numbers")
except:
    print("wrong input")
else:
    print("no exceptions")
finally:
    print("this will execute no matter what")

valid = False
while not valid:
    try:
        n=int(input("Enter a number: "))
        while n%2==0:
            print("bye")
            n=int(input("Enter a number: "))
            valid = True
    except ValueError:
        print("ivalid")