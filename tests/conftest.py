import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import expenses  # noqa: E402


@pytest.fixture(autouse=True)
def empty_expenses():
    """Start and end every test with an empty global expense list."""
    expenses.expenses.clear()
    yield
    expenses.expenses.clear()
