payments = []

def add_payment():
    name = input("Enter Client Name (or 'back'):").strip()
    if name.lower == "back":
        return

    amount_input = input("Enter Payment Amount:").strip()

    try:
        amount = float(amount_input)
        if amount <= 0:
            print("Amount Must be Positive.")
            return

        record = {
            "name": name,
            "amount": amount
        }

        payments.append(record)
        print("Payment Added Successfully!")

    except ValueError:
        print("Invalid Amount.")


def view_ranked_payments():
    if not payments:
        print("No Payments to Show.")
        return
    
    sorted_payments = sorted(payments, key=lambda record: record["amount"], reverse=True)

    print("\n---Payments Ranked by Amount---")
    for i in range(len(sorted_payments)):
        record = sorted_payments[i]
        print(f"{i + 1}. {record['name']} - ₹{record['amount']}")

while True:
    print("\n1.Add Payment")
    print("2.View Ranked Payments")
    print("3.Exit")

    choice = input("Choose an option:").strip()

    if choice == "1":
        add_payment()
    elif choice == "2":
        view_ranked_payments()
    elif choice == "3":
        print("Exiting program..")
        break

    else:
        print("Invalid Option.")


