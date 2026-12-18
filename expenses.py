expenses = []


def add_expense(name, amount, category):
    expenses.append({"name": name, "amount": amount, "category": category})


def total():
    t = 0
    for e in expenses:
        t += e["amount"]
    return t


def by_category(cat):
    return [e for e in expenses if e["category"] == cat]


def average():
    if not expenses:
        return 0
    return total() / len(expenses)


if __name__ == "__main__":
    add_expense("Tea", 20, "food")
    add_expense("Bus", 50, "travel")
    add_expense("Lunch", 150, "food")
    print("Total:", total())
    print("Average:", average())
