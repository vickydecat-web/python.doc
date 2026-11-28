currency = input("Choose currency ($/₹):")
earnings = []

while True:
    user_input = input("enter client's payment (or type 'done)'")

    if user_input.lower() == "done": break

    try: 
        amount = float(user_input)   
        if amount < 0:
            print("payment cannot be negative")
            continue
        earnings.append(amount)
    except ValueError:
        print("Invalid input. Please enter a number.")

if len(earnings) == 0:
    print("no earnings recorded")        
else: 
    total = sum(earnings)
    average = total/len(earnings)
    highest = max(earnings)
    lowest = min(earnings)

    print(f"Total earnings : {currency}{total}INR")
    print(f"Average per client: {currency}{average}INR")
    print(f"Highest payment: {currency}{highest}INR")
    print(f"Lowest Payment: {currency}{lowest}INR")

#my first program and i am seeing it working like a miracle! I today actually build 'something'30th January 2026.