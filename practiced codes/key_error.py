
# Business Purpose: Retrieve employee information.
# Error Explained: KeyError occurs when accessing
# a dictionary key that does not exist.

try:
    employee = {
        "name": "Rahul",
        "age": 25,
        "salary": 30000
    }

    department = employee["department"]

    print("Employee department:", department)

except KeyError as error:
    print("Employee department not found.")
    print("Error details:", error)

else:
    print("Employee details retrieved successfully.")

finally:
    print("Employee lookup process completed.")
