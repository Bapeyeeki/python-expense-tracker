import pytest

from expense import Expense
from storage import save_expenses, load_expenses

def test_create_expense():
    expense = Expense("Coffee", "Food", 1250)

    assert expense.name == "Coffee"
    assert expense.category == "Food"
    assert expense.amount == 1250


def test_zero_amount():
    with pytest.raises(ValueError):
        Expense("Coffee", "Food", 0)


def test_negative_amount():
    with pytest.raises(ValueError):
        Expense("Coffee", "Food", -100)

def test_empty_name():
    with pytest.raises(ValueError):
        Expense("", "Food", 1000)


def test_empty_category():
    with pytest.raises(ValueError):
        Expense("Coffee", "", 1000)

def test_amount_one():
    expense = Expense("Coffee", "Food", 1)

    assert expense.amount == 1

def test_name_with_comma(tmp_path):
    filename = tmp_path / "expenses.json"

    expenses = [
        Expense("Coffee, large", "Food", 1250)
    ]

    save_expenses(expenses, filename)

    loaded = load_expenses(filename)

    assert len(loaded) == 1
    assert loaded[0].name == "Coffee, large"
    assert loaded[0].category == "Food"
    assert loaded[0].amount == 1250