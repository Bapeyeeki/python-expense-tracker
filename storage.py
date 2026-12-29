import json

from expense import Expense


def save_expenses(expenses, filename):
    data = [
        {
            "name": expense.name,
            "category": expense.category,
            "amount": expense.amount
        }
        for expense in expenses
    ]

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def load_expenses(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return []

    return [
        Expense(item["name"], item["category"], item["amount"])
        for item in data
    ]