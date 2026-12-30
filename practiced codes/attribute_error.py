
# Business Purpose: Update employee records.
# Error Explained: AttributeError occurs when an object
# does not support the requested method or attribute.

try:
    employees = ("Rahul", "Priya", "Amit")
    employees.append("Abhi")
    print("updated employees:", employees)

except AttributeError as error:
    print("Unable to update employee records.")
    print("Error details:", error)

else:
    print("Employee records updated successfully.")

finally:
    print("Employee record operation completed.")
