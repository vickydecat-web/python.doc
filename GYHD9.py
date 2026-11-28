payments = []

def classify_payment(amount):
    if amount < 500:
        return "SMALL"
    elif amount < 2000:
        return "MEDIUM"
    else:
        return "LARGE"

def add_payment():
    name = input("Enter client name (or 'back'):").strip()

    if name.lower == "back":
        return
    
    amount_input = input("Enter Payment Amount.")

    try:
        amount = float(amount_input)
        if amount <= 0:
            print("Amount must be positive.")
            return
        
        category = classify_payment(amount)

        record = {
            "name": name,
            "amount" : amount,
            "category": category
        }

        payments.append(record)
        print("Payment recorded Successfuly!")
    
    except ValueError:
        print("Invalid amount.")

def view_payments():
    if not payments:
        print("No payments recorded.")
        return
    
    print("\n---Payment Records---")
    for i, record in enumerate(payments, start=1):
        print(
            f"{i}. {record['name']}\n"
            f"₹{record['amount']}\n"
            f"{record['category']}"
        )

def summary_by_category():
    counts = {"SMALL":0, "MEDIUM":0, "LARGE":0}

    for record in payments:
        counts[record["category"]] += 1

    print("\n---Category Summary---")
    for category, count in counts.items():
        print(f"{category}:{count}")

while True:
    print("\n1.Add Payment Records")
    print("2.View All Records")
    print("3.Category Summary")
    print("4.Exit")

    choice = input("Choose an option:").strip()

    if choice == "1":
        add_payment()
    elif choice == "2":
        view_payments()
    elif choice == "3":
        summary_by_category()
    elif choice == "4":
        print("Exiting..")
        break

    else:
        print("Invalid Option.")