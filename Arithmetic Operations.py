try:
    n1=float(input("enter first number"))
    n2=float(input("enter second number"))
    addition = n1 + n2
    print(addition)
    subtraction = n1 - n2
    print(subtraction)
    multiplication = n1 * n2
    print(multiplication)
    division = n1 / n2
    print(division)
except ZeroDivisionError:
       print("Cannot perform division by zero,Please use a non-zero second number.")
except ValueError:
       print("Invalid input. Please enter valid numbers (integers or decimals).")


