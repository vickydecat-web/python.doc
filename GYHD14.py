payments = []

def add_payments():
    name = input("Enter client name (or 'back'):").strip()
    if name.lower() == "back" :
        return
    amount_input = input("Enter payment amount:").strip()

    try:
        amount = float(amount_input)
        if amount <= 0 :
            print("Amount must be positive.")

        payments.append({
            "name" : name,
            "amount" : amount
        })
        
        print("Payment Added Successfully!")

    except ValueError:
        print("Invalid Amount.")


def view_payments():
    if not payments:
        print("No payment recorded yet.")
        return

    print("\n---PAYMENTS---")
    for i, record in enumerate(payments, start=1):
        print(f"{i}. {record['name']} - ₹{record['amount']}")


def prepare_ai_prompt():
    if not payments:
        print("No Data recorded yet to send to AI.")
        return
    
    prompt = "Analyze the following client payment data:\n\n"

    for record in payments:
        prompt += f"- Client: {record['name']}, Amount Paid: ₹{record['amount']}\n"

    prompt += (
        "\nPlease provide insights such as:\n"
        "1.Highest Paying Clients\n"
        "2.Total Revenue\n"
        "3.Any noticeable patterns\n"
    )

    print("\n---AI PROMPT (copy this)---")
    print(prompt)

while True:
    print("\n1.Add Payment")
    print("2.View Payments")
    print("3.Prepare AI Prompt")
    print("4.Exit")

    choice = input("Choose an option:").strip()

    if choice == "1":
        add_payments()
    elif choice == "2":
        view_payments()
    elif choice == "3":
        prepare_ai_prompt()
    elif choice == "4" :
        print("Exiting..")
        break

    else:
        print("Invalid Option.")