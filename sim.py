print("Which operation do you want to do?")
print("Type + for addition")
print("Type - for subtraction")
print("Type * for multiplication")
print("Type / for division")

op = input('Enter your choice here = ')

try:

    if op == '+'  :
        num1 = int(input("Enter the first number: "))
        num2 = float(input("Enter the second number here: "))
        add = num1 + num2

        print("{0} + {1} is {2}".format(num1, num2, add))


    elif op == '-' :
        num1 = float(input("Enter the first number here: "))
        num2 = float(input("Enter the second number here: "))
        sub = num1 - num2

        print("{0} - {1} is {2}".format(num1, num2, sub))


    elif op == '*' :
        num1 = float(input("Enter the first number here: "))
        num2 = float(input("Enter the second number here: "))
        multi = num1 * num2

        print("{0} * {1} is {2}".format(num1, num2, multi))


    elif op == '/' :
        num1 = float(input("Enter the first number here: "))
        num2 = float(input("Enter the second number here: "))
        division = num1 / num2

        print("{0} / {1} is {2}".format(num1, num2, division))


    else :
        print("something went wrong!")

except ZeroDivisionError:
    print(" COULD NOT PERFORM THE OPERATION")