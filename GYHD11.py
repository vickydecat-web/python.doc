payments = []

def add_payment():
    name = input("Enter client name:").strip
    amount_input = input("Enter payment amount:").strip()

    try:
        amount = float(amount_input)
        if amount <= 0:
            print("Amount must be positive.")
            return

        record = {
            "name" : name,
            "amount" : amount
        }

        payments.append(record)
        print("Payment added successfully!")

    except ValueError:
        print("Invalid Amount.")

def view_all_payments():
    if not payments:
        print("No Payments recorded")
        return

    print("\n---All Payments---")
    for i, record in enumerate(payments, start=1):
        print(f"{i}. {record['name']} - ₹{record['amounts']}")



def search_by_name():
    if not payments:
        print("No payments recorded.")
        return

    search_text = input("Enter name to search:").strip()

    found = False

    print("\n---Search Result---")
    for record in payments:
        if search_text in record["name"]:
            print(f"{record['name']} - ₹{record['amount']}")
            found = True

    if not found:
        print("No matching records found.")

while True:
    print("\n1.Add Payment")
    print("2.View All Payments")
    print("3.Search by Client Name")
    print("4.Exit")

    choice = input("Choose an option:").strip()

    if choice == "1":
        add_payment()
    elif choice == "2":
        view_all_payments()
    elif choice == "3":
        search_by_name()
    elif choice == "4":
        print("Exiting Program..")
        break

    else:
        print("Invalid option.")
