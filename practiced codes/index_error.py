
# Business Purpose: Retrieve employee details.
# Error Explained: IndexError occurs when accessing
# an index that does not exist in a list.

try:
    employees = ["Rahul", "Priya", "Amit"]

    employee_name = employees[5]

    print("Employee name:", employee_name)

except IndexError as error:
    print("Employee index does not exist.")
    print("Error details:", error)

else:
    print("Employee details retrieved successfully.")

finally:
    print("Employee lookup process completed.")
