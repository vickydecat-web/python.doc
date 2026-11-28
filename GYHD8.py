payments = []

def add_payment():
    amount_input = input("Enter payment amount (or 'back'):").strip()
    if amount_input.lower() == "back":
        return
    try:
        amount = float(amount_input)
        if amount <= 0:
            print("Amount must be Positive.")
            return
        
        payments.append(amount)
        print("Payment Added Successfully!")

    except ValueError:
        print("Invalid Amount.")

def classify_payment(amount):
        if amount < 500:
            return "SMALL" 
        elif amount < 2000:
            return "MEDIUM"
        else:
            return "LARGE"

def generate_report():
    if not payments:
        print("No Payments available.")
        return
    
    small_count = 0
    medium_count = 0
    large_count = 0

    print("\n---Payment Classification Report---")

    for amount in payments:
        category = classify_payment(amount)
        print(f"{amount} -> {category}")

        if category == "SMALL":
            small_count += 1
        elif category == "MEDIUM":
            medium_count += 1
        else:
            large_count += 1
            
    print("\n---Summary---")
    print(f"\nSmall Payments - {small_count}")
    print(f"\nLarge Payments - {large_count}")
    print(f"\nMedium Payments - {medium_count}")



while True:
    print("\n1.Add Payments") 
    print("2.Generate Report") 
    print("3.Exit") 
    
    choice = input("Choose any option:")

    if choice == "1":
        add_payment()
    elif choice == "2":
        generate_report()
    elif choice == "3" :
        print("exiting...")
        break

    else:
        print("Invalid Option.")