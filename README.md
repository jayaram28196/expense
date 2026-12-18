# Expense Tracker

A small Python expense tracker. You can add expenses, see the total and average,
filter by category, and save your expenses to a CSV file to load them back later.

It uses only Python's standard library, so it needs nothing extra to run.

## Requirements

- Python 3.6 or newer
- [pytest](https://pytest.org), only if you want to run the tests

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/jayaram28196/expense.git
   ```

2. Go into the folder:

   ```bash
   cd expense
   ```

3. (Optional) Install pytest to run the tests:

   ```bash
   pip install pytest
   ```

## Quick start

Run the demo script:

```bash
python expenses.py
```

It adds three sample expenses and prints:

```
Total: 220
Average: 73.33333333333333
```

## Usage

### Tracking expenses

Create an `ExpenseTracker` and add expenses to it. Each expense has a name,
an amount and a category.

```python
from expenses import ExpenseTracker

tracker = ExpenseTracker()
tracker.add_expense("Tea", 20, "food")
tracker.add_expense("Bus", 50, "travel")
tracker.add_expense("Lunch", 150, "food")

print(tracker.total())              # 220
print(tracker.average())            # 73.33333333333333
print(tracker.by_category("food"))  # the Tea and Lunch expenses
```

| Method | What it does |
|---|---|
| `add_expense(name, amount, category)` | Adds an expense |
| `total()` | Returns the sum of all amounts (0 if there are none) |
| `average()` | Returns the average amount (0 if there are none) |
| `by_category(category)` | Returns the expenses in that category. Matching is case-sensitive, so `"food"` and `"Food"` are different |
| `expenses` | The list of expenses, each a dict with `name`, `amount` and `category` |

Each `ExpenseTracker` keeps its own list, so you can use several at once.

### Saving and loading

`storage.py` saves expenses to a CSV file and loads them back.

```python
from expenses import ExpenseTracker
from storage import save_expenses, load_expenses

tracker = ExpenseTracker()
tracker.add_expense("Tea", 20, "food")

# Save to expenses.csv in the current folder
save_expenses(tracker.expenses)

# Later: load them into a new tracker
tracker = ExpenseTracker()
tracker.expenses.extend(load_expenses())
print(tracker.total())  # 20
```

| Function | What it does |
|---|---|
| `save_expenses(expenses, path="expenses.csv")` | Writes the expenses to a CSV file, replacing what was there |
| `load_expenses(path="expenses.csv")` | Reads expenses from a CSV file and returns them as a list |

Things to know:

- Both functions use `expenses.csv` unless you pass another path, for example
  `save_expenses(tracker.expenses, "march.csv")`.
- Amounts are loaded back as numbers: `20` becomes an int and `50.5` a float.
- Loading a file that doesn't exist returns an empty list, so the first run works.
- Loading a file without the `name`, `amount` and `category` columns raises a `ValueError`.
- Names with commas or quotes are saved and loaded correctly.

The CSV file looks like this, and you can open it in Excel or Google Sheets:

```
name,amount,category
Tea,20,food
Bus,50.5,travel
```

### Module-level functions

Older code can still call the functions directly, without a class. They all
share one tracker:

```python
from expenses import add_expense, total, average, by_category

add_expense("Tea", 20, "food")
print(total())  # 20
```

## Running the tests

From the project folder:

```bash
python -m pytest
```

The tests are in the `tests/` folder and cover every function. Any files they
write go in a temporary folder, so your own `expenses.csv` is never touched.

## Project layout

```
expense/
├── expenses.py        # ExpenseTracker class and the demo script
├── storage.py         # Save and load expenses as CSV
├── tests/             # pytest unit tests
├── .gitignore
└── README.md
```
