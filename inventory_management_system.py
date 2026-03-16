''' 
|Objective|
-Create a simple inventory management system to manage products and their stock levels.
|Requirements|
-Use a dictionary to store product names and their quantities.
|Implement the following options|
-Add a new product
-Update product stock
-View all products
-Remove a product
-Display an appropriate message if a product does not exist.
-Show the complete inventory list.
|Concepts Covered|
-Dictionaries, Conditional statements, Loops, User input handling
'''

# sample inventory data
inventory = {
    "Head_set": 300,
    "Speaker": 500,
    "Mouse": 250,
    "Laptop": 50,
    "Cleanser": 400,
    "Sticker": 120,
    "Bluetooth": 200,
    "Power_bank": 150,
    "Connecters": 300,
    "Adapters": 230,
    "Mini_fan": 100,
    "Mother_board": 120,
    "Key_board": 75,
    "Monitor": 20
}

while True:
    print("\nINVENTORY MANAGEMENT SYSTEM")
    print("1. Add New Product")
    print("2. Update Product Stock")
    print("3. View All Products")
    print("4. Remove Product")
    print("5. Show Complete Inventory")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # Add new product
    if choice == "1":
        product = input("Enter product name: ")

        if product in inventory:
            print("Product already exists.")
        else:
            qty = int(input("Enter quantity: "))
            inventory[product] = qty
            print("Product added successfully.")

    # Update stock
    elif choice == "2":
        product = input("Enter product name to update: ")

        if product in inventory:
            qty = int(input("Enter new quantity: "))
            inventory[product] = qty
            print("Stock updated successfully.")
        else:
            print("Product does not exist.")

    # View all products
    elif choice == "3":
        print("\nProduct List")
        print("-" * 30)

        for product, qty in inventory.items():
            print(f"{product}: {qty}")

    # Remove product
    elif choice == "4":
        product = input("Enter product name to remove: ")

        if product in inventory:
            del inventory[product]
            print("Product removed successfully.")
        else:
            print("Product does not exist.")

    # Show complete inventory
    elif choice == "5":
        print("\nComplete Inventory")
        print("-" * 30)

        for product, qty in inventory.items():
            print(f"{product}: {qty}")

    # Exit
    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print("Invalid choice. Please try again.")


