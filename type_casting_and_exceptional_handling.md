Type Casting and Exception Handling
1. Type casting
input() always returns a string (str), even when the user enters a number.
number = input("Enter a number: ")
print(type(number))  # <class 'str'>
Convert the input before doing calculations:
number = int(input("Enter a number: "))
print(number / 2)
Remember:
- TypeError: the operation uses an unsuitable data type, e.g. "12" / 2.
- ValueError: the type is acceptable, but the value is invalid, e.g. int("hello").
2. What is an exception?
An exception is an error that occurs while a program is running. For example, 10 / 0 raises ZeroDivisionError.

Common exceptions:
Exception	Meaning
ValueError	"Invalid value, e.g. int(""hello"")"
TypeError	Unsupported operation between types
ZeroDivisionError	Division by zero
3. try and except
Use try for code that may fail and except to handle a specific error.
try:
    age = int(input("Enter your age: "))
    print(age)
except ValueError:
    print("Please enter a valid whole number.")
If the input is invalid, Python skips the remaining try statements and runs the matching except block.
4. Multiple except blocks
Use separate handlers when you want to respond differently to different errors.
try:
    first_number = int(input("First number: "))
    second_number = int(input("Second number: "))
    result = first_number / second_number

except ValueError:
    print("Enter valid whole numbers.")

except ZeroDivisionError:
    print("Cannot divide by zero.")
Python runs only the handler that matches the exception.
5. Using as error
as error stores the exception so you can display its message.
try:
    number = int("hello")
except ValueError as error:
    print("Error:", error)
6. else
The else block runs only when the try block completes without an exception.
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Invalid input.")
else:
    print("You entered:", number)
7. finally
The finally block runs whether an exception occurs or not. It is commonly used for cleanup.
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Result:", result)
finally:
    print("Program finished.")
8. Complete example
try:
    first_number = int(input("Enter the first number: "))
    second_number = int(input("Enter the second number: "))
    result = first_number / second_number

except ValueError as error:
    print("Please enter valid whole numbers.")
    print("Details:", error)

except ZeroDivisionError:
    print("The second number cannot be zero.")

else:
    print("Result:", result)

finally:
    print("Execution completed.")
Execution flow
Situation	Blocks that run
No error	try → else → finally
Handled error	try → matching except → finally
Key points
- Convert input() values before performing calculations.
- Use specific exception types instead of a broad except.
- else runs only when try succeeds.
- finally runs whether the operation succeeds or fails.
- Keep the try block focused on code that may raise the expected exception.
Practice
1. Ask the user for two numbers and divide them.
2. Handle invalid input using ValueError.
3. Handle division by zero using ZeroDivisionError.
4. Print a success message in else and a completion message in finally.