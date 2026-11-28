payments = []
def add_payment():
    name = input("Enter client name (or 'back'):").strip()
    
    if name.lower() == "back":
        return
    
    amount_input = input("Enter payment amount.").strip()

    try:
        amount = float(amount_input)
        if amount <= 0:
            print("Amount must be positive.")
            return
        
        payments.append({
            "name" : name,
            "amount" : amount 
        })
        
        print("Payment Added Successfully")

    except ValueError:
        print("Invalid Amount.")

def view_payments():
    if not payments :
        print("No Payment Recorded.")
        return

    print("\n---Payments---")
    for i, record in enumerate(payments, start=1):
        print(f"{i}. {record['name']} - ₹ {record['amount']}")

def delete_payments():
    if not payments:
        print("No paymentsto delete.")
        return

    view_payments()

    choice_input = input("Enter record number to delete.").strip()

    try:
        index = int(choice_input) - 1

        if index < 0 or index > len(payments):
            print("Invalid record number.")
            return

        confirm = input("Are you sure you want to delete this record? (yes/no):").strip().lower()

        if confirm == "yes":
            deleted = payments.pop(index)
            print(f"Deleted payment: {deleted['name']} - ₹{deleted['amount']}")
        
        else: print("Deletion cancelled.")

    except ValueError:
        print("Choose and option:")

while True:
    print("\n1.Add Payment")
    print("2.View Payments")
    print("3.Delete Payments")
    print("4.Exit")

    choice = input("Choose an option:").strip()

    if choice == "1":
        add_payment()
    elif choice == "2":
        view_payments()
    elif choice == "3":
        delete_payments()
    elif choice == "4":
        print("Exiting Program..")
        break
    else:
        print("Invalid option.")
                  

    #'delete the record'.

                  