
# Business Purpose: Calculate the customer order total.
# Error Explained: TypeError occurs when incompatible
# data types are used in an operation.

try:
    product_price = 1500
    delivery_charge = int("100")

    total_amount = product_price + delivery_charge

    print("Total amount:", total_amount)

except TypeError as error:
    print("Invalid data types used.")
    print("Error details:", error)

else:
    print("Order calculation completed successfully.")

finally:
    print("Order processing completed.")
