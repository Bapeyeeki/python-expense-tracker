from expense import Expense
from tracker import ExpenseTracker
from storage import save_expenses, load_expenses


def main():
    tracker = ExpenseTracker()
    filename = "expenses.json"

    try:
        tracker.expenses = load_expenses(filename)
    except (ValueError, KeyError, TypeError, OSError) as error:
        print(f"Could not load expenses: {error}")
        return

    while True:
        print("\n=== EXPENSE TRACKER ===")
        print("1. Add Expense")
        print("2. View Total Expenses")
        print("3. Remove Expense")
        print("4. View Expenses by Category")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            name = input("Enter expense name: ").strip()
            category = input("Enter expense category: ").strip()

            try:
                amount = int(input("Enter amount in grosze: "))
                expense = Expense(name, category, amount)
            except ValueError as error:
                print(f"Invalid data: {error}")
                continue

            tracker.add_expense(expense)
            save_expenses(tracker.expenses, filename)
            print(f"Added: {expense}")

        elif choice == "2":
            total = tracker.get_total_expenses()
            print(f"Total expenses: {total / 100:.2f} PLN")

        elif choice == "3":
            if not tracker.expenses:
                print("No expenses to remove.")
                continue

            for number, expense in enumerate(tracker.expenses, start=1):
                print(f"{number}. {expense}")

            try:
                number = int(input("Enter expense number to remove: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if 1 <= number <= len(tracker.expenses):
                expense = tracker.expenses[number - 1]

                if tracker.remove_expense(expense):
                    save_expenses(tracker.expenses, filename)
                    print(f"Removed: {expense}")
            else:
                print("Invalid expense number.")

        elif choice == "4":
            category = input("Enter category: ").strip()
            expenses = tracker.get_expenses_by_category(category)

            if expenses:
                for expense in expenses:
                    print(expense)
            else:
                print(f"No expenses found in category '{category}'.")

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()