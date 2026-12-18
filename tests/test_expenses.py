import pytest

import expenses
from expenses import add_expense, average, by_category, total


def add_sample():
    add_expense("Tea", 20, "food")
    add_expense("Bus", 50, "travel")
    add_expense("Lunch", 150, "food")


# add_expense

def test_add_expense_stores_all_fields():
    add_expense("Tea", 20, "food")
    assert expenses.expenses == [{"name": "Tea", "amount": 20, "category": "food"}]


def test_add_expense_keeps_order():
    add_sample()
    assert [e["name"] for e in expenses.expenses] == ["Tea", "Bus", "Lunch"]


# total

def test_total_of_empty_list_is_zero():
    assert total() == 0


def test_total_single_expense():
    add_expense("Tea", 20, "food")
    assert total() == 20


def test_total_adds_all_amounts():
    add_sample()
    assert total() == 220


def test_total_with_decimals():
    add_expense("Coffee", 10.25, "food")
    add_expense("Snack", 5.5, "food")
    assert total() == pytest.approx(15.75)


# by_category

def test_by_category_returns_matching_expenses():
    add_sample()
    assert [e["name"] for e in by_category("food")] == ["Tea", "Lunch"]


def test_by_category_single_match():
    add_sample()
    assert by_category("travel") == [{"name": "Bus", "amount": 50, "category": "travel"}]


def test_by_category_no_match_returns_empty():
    add_sample()
    assert by_category("rent") == []


def test_by_category_is_case_sensitive():
    add_sample()
    assert by_category("Food") == []


# average

def test_average_of_empty_list_is_zero():
    assert average() == 0


def test_average_single_expense():
    add_expense("Tea", 20, "food")
    assert average() == 20


def test_average_of_sample():
    add_sample()
    assert average() == pytest.approx(220 / 3)


# running the script

def test_script_prints_correct_output():
    import subprocess
    import sys
    from pathlib import Path

    script = Path(expenses.__file__)
    result = subprocess.run(
        [sys.executable, str(script)], capture_output=True, text=True, check=True
    )
    assert result.stdout.splitlines() == ["Total: 220", "Average: 73.33333333333333"]
