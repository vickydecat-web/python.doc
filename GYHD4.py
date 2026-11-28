payments = []

def add_payment():
    amount_input = input("Enter payment amount:")

    try:
        amount = float(amount_input)

        if amount <=0:
            print("Amount must be positive.")
            return

        payments.append(amount)
        print("Payment added sucessfully.")

    except ValueError:
        print("Invalid number entered")

def view_payments():
    if not payments:
        print("No payments recorded.")
        return
    
    print("\n---Payments---")
    for i, amount in enumerate(payments, start=1):
        print(f"{i}. ₹{amount}")

def show_summary():
    if not payments:
        print("No data to summarize")
        return

    total = sum(payments)
    average = total/len(payments)
    print("\n---Summary---")
    print(f"Total: ₹{total}")
    print(f"Average: ₹{average:.2f}")


       
while True:
    print("\n1.Add Payment")
    print("2.View Payments")
    print("3.Show Summary")
    print("4.Exit")

    choice = input("Choose an option:").strip()

    if choice == "1":
        add_payment()
    elif choice == "2" :
        view_payments()
    elif choice == "3":
        show_summary()
    elif choice == "4" :
        print("Exiting program..")
        break
   
    else:
        print("Invalid option. Try again.")