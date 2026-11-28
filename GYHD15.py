payments = []

def add_payments():
    name = input("Enter client name(or 'back'):").strip()
    amount_input = input("Enter payment amount:").strip()

    try:
        amount = float(amount_input)
        if amount <= 0:
            print("Amount must be positive.")
            return
        
        payments.append({
            "name": name,
            "amount" : amount
        })

        print("Payment added successfuly!")

    except ValueError:
        print("Invalid amount.")

def prepare_ai_prompt():

    prompt  = "Analyze the following client payment data:\n\n"
    
    for record in payments:
     prompt += f"- Client: {record['name']}, Amount Paid: ₹{record['amount']}\n"

     prompt += "\nReturn Insights in this  format:\n"
     prompt += "TOTAL_REVENUE:\n"
     prompt += "TOP_CLIENT:\n"
     return prompt

def simulate_ai_response(prompt):
    #this simulates what an AI might return
    total = sum(record["amount"] for record in payments)
    top_client = max(payments, key=lambda r: r["amount"])

    response = (
        f"TOTAL_REVENUE: ₹{total}\n"
        f"TOP_CLIENT: {top_client['name']}(₹{top_client['amount']})\n"
    )
    return response

def process_ai_output(ai_output):
    print("\n---AI INSIGHTS---")

    lines = ai_output.splitlines()

    for line in lines:
        if line.startswith("TOTAL_REVENUE"):
            print("Total Revenue -", line.split(":")[1].strip())

while True:
    print("\n1.Add Payment")
    print("2.Run AI Analysis")
    print("3.Exit")

    choice = input("Choose an option:").strip()
    
    if choice == "1":
        add_payments()
    elif choice == "2":
        if not payments:
            print("no data for AI analysis")
            continue

        prompt = prepare_ai_prompt()
        ai_output = simulate_ai_response(prompt)
        process_ai_output(ai_output)

    elif choice == "4":
        print("Exiting program.")
        break

    else:
        print("Invalid option")


    