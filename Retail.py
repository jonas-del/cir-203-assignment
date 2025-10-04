
inventory = {
    "Laptop": 15,
    "Smartphone": 8,
    "Headphones": 25,
    "Keyboard": 5,
    "Mouse": 12
}

print("Initial Inventory:")
print(inventory)



inventory["Monitor"] = 10                 
inventory["Smartphone"] = 18             

print("\nInventory after addition and update:")
print(inventory)


def low_stock_products(inv_dict):
    return {product: qty for product, qty in inv_dict.items() if qty < 10}

low_stock = low_stock_products(inventory)
print("\nProducts with stock less than 10:")
print(low_stock)



del inventory["Keyboard"]   

print("\nInventory after removing discontinued product (Keyboard):")
print(inventory)



print("\nProduct List with Quantities:")
for product, quantity in inventory.items():
    print(f"{product}: {quantity}")
