class ExpenseTracker:
    """Keeps a list of expenses and answers questions about them."""

    def __init__(self):
        self.expenses = []

    def add_expense(self, name, amount, category):
        self.expenses.append({"name": name, "amount": amount, "category": category})

    def total(self):
        t = 0
        for e in self.expenses:
            t += e["amount"]
        return t

    def by_category(self, cat):
        return [e for e in self.expenses if e["category"] == cat]

    def average(self):
        if not self.expenses:
            return 0
        return self.total() / len(self.expenses)


# Module-level functions kept so existing code keeps working.
# They all use one shared tracker, and `expenses` is that tracker's list.
_default_tracker = ExpenseTracker()
expenses = _default_tracker.expenses


def add_expense(name, amount, category):
    _default_tracker.add_expense(name, amount, category)


def total():
    return _default_tracker.total()


def by_category(cat):
    return _default_tracker.by_category(cat)


def average():
    return _default_tracker.average()


if __name__ == "__main__":
    tracker = ExpenseTracker()
    tracker.add_expense("Tea", 20, "food")
    tracker.add_expense("Bus", 50, "travel")
    tracker.add_expense("Lunch", 150, "food")
    print("Total:", tracker.total())
    print("Average:", tracker.average())
