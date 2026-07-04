import os

expenses = []

# Load previous expenses
if os.path.exists("expenses.txt"):
    with open("expenses.txt", "r") as file:
        for line in file:
            expenses.append(float(line.strip()))

while True:

    print("\n" + "=" * 50)
    print("          PERSONAL EXPENSE TRACKER")
    print("=" * 50)

    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Summary")
    print("4. Delete Expense")
    print("5. Clear All Expenses")
    print("6. Save & Exit")

    choice = input("\nEnter your choice: ")

    # ---------------- Add Expense ----------------
    if choice == "1":

        try:
            amount = float(input("Enter expense amount: "))

            if amount <= 0:
                print("Expense must be greater than zero.")
                continue

            expenses.append(amount)

            print("Expense added successfully.")

        except ValueError:
            print("Invalid input.")

    # ---------------- View Expenses ----------------
    elif choice == "2":

        if len(expenses) == 0:
            print("No expenses found.")

        else:
            print("\nExpense List")

            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. Rs. {expense:.2f}")

    # ---------------- Summary ----------------
    elif choice == "3":

        if len(expenses) == 0:
            print("No data available.")

        else:

            total = sum(expenses)
            average = total / len(expenses)
            highest = max(expenses)
            lowest = min(expenses)

            print("\nExpense Summary")
            print("-" * 30)
            print(f"Total Expenses : {len(expenses)}")
            print(f"Total Spent    : Rs. {total:.2f}")
            print(f"Average        : Rs. {average:.2f}")
            print(f"Highest        : Rs. {highest:.2f}")
            print(f"Lowest         : Rs. {lowest:.2f}")

    # ---------------- Delete ----------------
    elif choice == "4":

        if len(expenses) == 0:
            print("Nothing to delete.")

        else:

            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. Rs. {expense:.2f}")

            try:

                number = int(input("Enter expense number to delete: "))

                if 1 <= number <= len(expenses):

                    removed = expenses.pop(number - 1)
                    print(f"Removed Rs. {removed:.2f}")

                else:
                    print("Invalid number.")

            except ValueError:
                print("Enter a valid number.")

    # ---------------- Clear ----------------
    elif choice == "5":

        confirm = input("Delete ALL expenses? (yes/no): ")

        if confirm.lower() == "yes":
            expenses.clear()
            print("All expenses deleted.")

    # ---------------- Exit ----------------
    elif choice == "6":

        with open("expenses.txt", "w") as file:

            for expense in expenses:
                file.write(str(expense) + "\n")

        print("Expenses saved successfully.")
        print("Thank you for using Expense Tracker.")
        break

    else:
        print("Invalid option.")