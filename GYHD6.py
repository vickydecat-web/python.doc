FILENAME = "payments.txt"
payments = []

def load_payments():
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                payments.append(float(line.strip()))
    except FileNotFoundError:
        pass

def save_payment(amount):
    with open(FILENAME, "a") as file:
        file.write(f"{amount}\n")

    
def get_valid_menu_choice():
    while True:
        choice = input("Choose an option(1-5):").strip()
        if choice in {"1", "2", "3", "4", "5"}:
            return choice
            print("Invlid choice. Please enter a number between 1 and 5.")

def add_payment():
    while True:
        amount_input = input("Enter payment amount (or 'back'):").strip()

        if amount_input.lower() == "back":
            return
        
        try:
            amount = float(amount_input)            

            if amount <= 0:
                print("Amount must be positive")
                continue

            payments.append(amount)
            save_payment(amount)
            print("Payment added successfully.")
            return

        except ValueError:
            print("Invalid number. Try again.")

def view_payments():
    if not payments:
        print("No payments recorded.")
        return
    print("\n---Payments---")
    for i, amount in enumerate(payments, start=1):
        print(f"{i}. ₹{amount}")

def show_summary():
    if not payments:
        print("No data to summarize.")
        return

    total = sum(payments)
    average = total/len(payments)

    print("\n---Summary---")
    print(f"Total: ₹{total}")
    print(f"Average: ₹{average:.2f}")

def clear_payments():
    confirm = input("Are you sure you want to delete ALL payments? (yes/no):").strip().lower()

    if confirm == "yes":
        payments.clear()
        open(FILENAME< "w").close()
        print("All payments cleared.")
    else:
        print("Deletion Cancelled.")

load_payments()

while True:
    print("\n1. Add Payment")
    print("2. View Payments")
    print("3. Show Summary")
    print("4. Clear All Payments")
    print("5. Exit")

    choice = get_valid_menu_choice()

    if choice == "1":
        add_payment()
    elif choice == "2":
        view_payments()
    elif choice == "3":
        show_summary()
    elif choice == "4":
        clear_payments()
    elif choice == "5":
        print("Goodbye.")
        break