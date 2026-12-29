import pytest

from expense import Expense
from tracker import ExpenseTracker


@pytest.fixture
def tracker():
    return ExpenseTracker()


def test_add_expense(tracker):
    expense = Expense("Coffee", "Food", 1250)

    tracker.add_expense(expense)

    assert len(tracker.expenses) == 1
    assert tracker.expenses[0] is expense


def test_empty_total(tracker):
    assert tracker.get_total_expenses() == 0


def test_total_expenses(tracker):
    tracker.add_expense(Expense("Coffee", "Food", 1250))
    tracker.add_expense(Expense("Bus", "Transport", 450))

    assert tracker.get_total_expenses() == 1700


def test_remove_expense(tracker):
    expense = Expense("Coffee", "Food", 1250)
    tracker.add_expense(expense)

    result = tracker.remove_expense(expense)

    assert result is True
    assert len(tracker.expenses) == 0


def test_filter_by_category(tracker):
    coffee = Expense("Coffee", "Food", 1250)
    bus = Expense("Bus", "Transport", 450)

    tracker.add_expense(coffee)
    tracker.add_expense(bus)

    result = tracker.get_expenses_by_category("Food")

    assert result == [coffee]


def test_remove_missing_expense(tracker):
    expense = Expense("Coffee", "Food", 1250)

    assert tracker.remove_expense(expense) is False

def test_filter_empty_category(tracker):
    coffee = Expense("Coffee", "Food", 1250)
    tracker.add_expense(coffee)

    result = tracker.get_expenses_by_category("Transport")

    assert result == []