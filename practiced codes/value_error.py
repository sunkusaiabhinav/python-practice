
# Business Purpose: Employee age validation
# Error Explained: ValueError occurs when an invalid value
# is provided during integer conversion.

try:
    age = int(input("Enter your age: "))

    print("Employee age:", age)

except ValueError as error:
    print("Invalid age entered.")
    print("Error details:", error)

else:
    print("Age validation completed successfully.")

finally:
    print("Employee validation process completed.")
