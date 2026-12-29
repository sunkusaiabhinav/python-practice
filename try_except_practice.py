# try block

# try:
#     a = 10
#     b = 2

#     result = a / b


#except block
# try:
#     a = 10
#     b = 0

#     result = a / b
# except ZeroDivisionError:
#     print("Cannot divide by zero")

#else block

# try:
#     a = 10
#     b = 2

#     result = a / b
# except ZeroDivisionError:
#     print("cannot divide by zero")
# else:
#     print("Program executed successfully")
#because no exception occurred inside the try block.

# try:
#     a = 10
#     b = 3
#     result = a / b
# except ZeroDivisionError:
#     print("Cannot divide by zero")
# else:
#     print("Program executed successfully")
# finally:
#     print("Program execution completed")



try:
    a = int(input("Enter a value: "))
    b = int(input("Enter b value: "))
    c = a / b
    print(f"Division of {a} and {b} is {c}")
except ZeroDivisionError:
    print("Second input must not be ZERO")
except ValueError:
    print("Incorrect input. Please enter integers")
else:
    print("Program execution is smooth")
finally:
    print("Program execution completed!")