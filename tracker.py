from expense import Expense

class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def get_total_expenses(self):
        return sum(expense.amount for expense in self.expenses)

    def remove_expense(self, expense):
        if expense in self.expenses:
            self.expenses.remove(expense)
            return True
        return False

    def get_expenses_by_category(self, category):
        return [expense for expense in self.expenses if expense.category == category]