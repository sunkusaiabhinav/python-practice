# try:
#     result = 10 / 0
# except Exception as error:
#     print("Something went wrong:", error)



# try:
#     number = int(input("Enter a number: "))
#     result = 100 / number

# except (ValueError, ZeroDivisionError) as error:
#     print("Error:", error)




# try:
#     first_number = float(input("Enter first number: "))
#     second_number = float(input("Enter second number: "))

#     operation = input("Choose operation (+, -, *, /): ")

#     if operation == "+":
#         result = first_number + second_number
#     elif operation == "-":
#         result = first_number - second_number
#     elif operation == "*":
#         result = first_number * second_number
#     elif operation == "/":
#         result = first_number / second_number
#     else:
#         raise ValueError("Invalid operation")

# except ValueError as error:
#     print("Input error:", error)

# except ZeroDivisionError:
#     print("Error: Cannot divide by zero.")

# else:
#     print("Result:", result)

# finally:
#     print("Calculator execution completed.")







# try:
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))

#     print("Addition:", num1 + num2)

# except ValueError:
#     print("Please enter valid numbers.")



# try:
#     number = int(input("Enter a number: "))
#     print("Number:", number)

# except ValueError as error:
#     print("Invalid value:", error)
#ValueError


#ZeroDivisionError
# try:
#     num1 = int(input("Enter first number: "))
#     num2 = int(input("Enter second number: "))

#     print("Result:", num1 / num2)

# except ZeroDivisionError:
#     print("Cannot divide by zero.")

# try:
#     num1 = int(input("enter first number: "))
#     num2 = int(input("enter second number: "))

#     result = num1 / num2

# except ValueError:
#     print("enter valid numbers.")

# except ZeroDivisionError:
#     print("Cannot divide by zero.")

# else:
#     print("Result:", result)


#Using else and finally
# try:
#     number = int(input("Enter a number: "))
#     result = number * 2

# except ValueError:
#     print("Invalid input.")

# else:
#     print("Calculation successful:", result)

# finally:
#     print("Program completed.")


#TypeError
try:
    result = "Python" + 10
    print(result)

except TypeError as error:
    print("Type error:", error)

