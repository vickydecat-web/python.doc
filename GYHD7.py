payments = []

def add_payment():
    amount_input = input("Enter payment amount ('or back):").strip()

    if amount_input.lower() == "back":
        return
    
    try:
        amount = float(amount_input)
        if amount <= 0 :
            print("Amount must be positive.")
            return
        
        payments.append(amount)
        print("Payment Added.")

    except ValueError:
        print("Invalid Amount.")

    
def filter_payments():
    if not payments:
        print("No Payment Available.")
        return

    threshold_input = input("Show payments ABOVE amount:").strip()
    try:
        threshold = float(threshold_input)
    except ValueError:
        print("Invalid Number.")
        return
    
    count = 0
    total = 0

    print("\n---Filter Payments---")
    for amount in payments:
        if amount > threshold:
            print(amount)
            count += 1
            total += amount

    if count == 0:
        print("No Payments Matched.")
    else:
        print(f"\nMatched count: {count}")
        print(f"Matched Total: {total}")

def view_all():
        if not payments:
            print("No payment recorded.")
            return
        
        print("\n---All Payments---")
        for i, amount in enumerate(payments , start=1):
            print(f"{i}. {amount}")

while True:
    print("\n1.Add Payment")
    print("2.View All Payments")
    print("3. Filter Payments")
    print("4.Exit")
        
    choice = input("Choose an Option:").strip()

    if choice == "1":
        add_payment()
    elif choice == "2":
        view_all()
    elif choice == "3": 
        filter_payments()
    elif choice == "4":
        print("Exiting Program..")
        break
    else:
        print("Invalid Option.")
