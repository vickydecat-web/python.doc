inventory = {}

while True:
    print("\n1. Add Product")
    print("2. Check Stock")
    print("3. View Inventory")
    print("4. Exit")

    choice = input("Choose an option:")

    if choice == "1":
        product = input("Enter Product name:").lower().strip()
        qty_input = input("Enter Quantity:")

        try:
            quantity = int(qty_input)

            if quantity < 0:
                print("Quantity cannot be negative.")
                continue

            if product in inventory:
                inventory[product] += quantity
            else:
                inventory[product] = quantity

            print(f"{product} updated sucessfully.")    

        except ValueError:
            print("Please Enter a Valid number.")    

    elif choice == "2":
        product = input("Enter product name to check:").lower()        

        if product in inventory:
            print(f"Stock available: {inventory[product]} ")

        else: 
            print("Product not found. ")


    elif choice == "3":    
        if not inventory:
            print("Inventory is Empty")
        else:
            print("\n---Inventory---")
            for product, quantity in inventory.items():
                print(f"{product}:{quantity}")
                
    
    elif choice == "4":
        print("Exiting Program.")
        break

    else:
        print("Invalid choice. Try again.")
            
