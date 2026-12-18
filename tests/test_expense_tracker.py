import pytest

import expenses
from expenses import ExpenseTracker


@pytest.fixture
def tracker():
    t = ExpenseTracker()
    t.add_expense("Tea", 20, "food")
    t.add_expense("Bus", 50, "travel")
    t.add_expense("Lunch", 150, "food")
    return t


def test_new_tracker_is_empty():
    t = ExpenseTracker()
    assert t.expenses == []
    assert t.total() == 0
    assert t.average() == 0
    assert t.by_category("food") == []


def test_add_expense_stores_all_fields():
    t = ExpenseTracker()
    t.add_expense("Tea", 20, "food")
    assert t.expenses == [{"name": "Tea", "amount": 20, "category": "food"}]


def test_total(tracker):
    assert tracker.total() == 220


def test_total_with_decimals():
    t = ExpenseTracker()
    t.add_expense("Coffee", 10.25, "food")
    t.add_expense("Snack", 5.5, "food")
    assert t.total() == pytest.approx(15.75)


def test_by_category(tracker):
    assert [e["name"] for e in tracker.by_category("food")] == ["Tea", "Lunch"]
    assert tracker.by_category("rent") == []


def test_average(tracker):
    assert tracker.average() == pytest.approx(220 / 3)


def test_trackers_are_independent():
    a, b = ExpenseTracker(), ExpenseTracker()
    a.add_expense("Tea", 20, "food")
    assert b.expenses == []
    assert a.expenses is not b.expenses


def test_tracker_does_not_touch_module_list(tracker):
    assert expenses.expenses == []


def test_module_functions_match_class(tracker):
    for e in tracker.expenses:
        expenses.add_expense(e["name"], e["amount"], e["category"])
    assert expenses.expenses == tracker.expenses
    assert expenses.total() == tracker.total()
    assert expenses.average() == tracker.average()
    assert expenses.by_category("food") == tracker.by_category("food")


def test_works_with_storage(tmp_path, tracker):
    from storage import load_expenses, save_expenses

    path = tmp_path / "out.csv"
    save_expenses(tracker.expenses, path)
    loaded = ExpenseTracker()
    loaded.expenses.extend(load_expenses(path))
    assert loaded.expenses == tracker.expenses
    assert loaded.total() == 220
