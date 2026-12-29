from expense import Expense
from storage import save_expenses, load_expenses


def test_save_and_load_expenses(tmp_path):
    filename = tmp_path / "expenses.json"

    expenses = [
        Expense("Coffee", "Food", 1250),
        Expense("Bus", "Transport", 450),
    ]

    save_expenses(expenses, filename)

    loaded = load_expenses(filename)

    assert len(loaded) == 2
    assert loaded[0].name == "Coffee"
    assert loaded[0].amount == 1250
    assert loaded[1].category == "Transport"


def test_load_missing_file(tmp_path):
    filename = tmp_path / "missing.json"

    loaded = load_expenses(filename)

    assert loaded == []