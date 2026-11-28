FILENAME = "expense.txt"

def load_expenses():
    expenses = []

    try:
        with open(FILENAME, "r") as file:
            for line in file:
                expenses.append(float(line.strip()))

    except FileNotFoundError:
        pass #file doesn't exist yet.
        
    return expenses 

def save_expenses(expenses):
    with open(FILENAME, "w") as file:
        for amount in expenses:
            file.write(f"{amount}\n")



def add_expense(expenses):
    exp_name = input("Enter expense name:")
    value = input("Enter expense amount:").strip()
    try:
        amount = float(value)
        tag = str(exp_name)

        if amount<= 0:
            print("Amount must be positive.")
            return
     
        expenses.append(tag)
        expenses.append(amount)
                
        save_expenses(expenses)
        print("Expenses saved.")

    except ValueError:
        print("Invalid number.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recored")
        return

    print("\n---Expenses---")
    for i, amount in enumerate(expenses, start=1):
        print(f"{i}. ₹{amount}")


def show_total(expenses):
    if not expenses:
        print("Nothing to calculate.")
        return

    total = sum(expenses)
    print(f"\nTotal spent: ₹{total}")


expenses = load_expenses()

while True:
    print("\n1.Add Expense")
    print("2.View Expenses")
    print("3. Show Total")
    print("4.Exit")

    choice = input("Choose an option:").strip()

    if choice == "1":
        add_expense(expenses)
    elif choice == "2":
        view_expenses(expenses)
    elif choice == "3":
        show_total(expenses)
    elif choice == "4":
        print("Exiting Program")
        break
    else:
        print("Invalid option")