def product_info(product_id, name, quantity, price):
    details = (
        f"Product ID: {product_id}\n"
        f"Product Name: {name}\n"
        f"Quantity: {quantity}\n"
        f"Price: Rs. {price}"
    )
    return details


# Main program
result = product_info(101, "Laptop", 2, 45000)
print(result)