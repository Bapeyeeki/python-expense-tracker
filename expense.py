class Expense:
    def __init__(self, name, category, amount):
        if not name.strip() or not category.strip():
            raise ValueError("Name and category cannot be empty.")

        if type(amount) is not int or amount <= 0:
            raise ValueError("Amount must be a positive integer in grosze.")

        self.name = name.strip()
        self.category = category.strip()
        self.amount = amount

    def __str__(self):
        return f"{self.name} | {self.category} | {self.amount / 100:.2f} PLN"