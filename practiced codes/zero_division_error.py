
# Business Purpose: Calculate average order value.
# Error Explained: ZeroDivisionError occurs when a number
# is divided by zero.

try:
    total_sales = 50000
    total_orders = 10

    average_order_value = total_sales / total_orders

    print("Average order value:", average_order_value)

except ZeroDivisionError as error:
    print("Cannot divide sales by zero orders.")
    print("Error details:", error)

else:
    print("Average calculation completed successfully.")

finally:
    print("Sales calculation process completed.")
