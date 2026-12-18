import pytest

from storage import FIELDS, _parse_amount, load_expenses, save_expenses

SAMPLE = [
    {"name": "Tea", "amount": 20, "category": "food"},
    {"name": "Bus", "amount": 50.5, "category": "travel"},
    {"name": "Lunch", "amount": 150, "category": "food"},
]


# _parse_amount

def test_parse_amount_whole_number_is_int():
    value = _parse_amount("20")
    assert value == 20 and isinstance(value, int)


def test_parse_amount_decimal_is_float():
    value = _parse_amount("50.5")
    assert value == 50.5 and isinstance(value, float)


def test_parse_amount_negative():
    assert _parse_amount("-5") == -5


def test_parse_amount_invalid_raises():
    with pytest.raises(ValueError):
        _parse_amount("abc")


# save_expenses

def test_save_writes_header_and_rows(tmp_path):
    path = tmp_path / "out.csv"
    save_expenses(SAMPLE, path)
    assert path.read_text(encoding="utf-8").splitlines() == [
        "name,amount,category",
        "Tea,20,food",
        "Bus,50.5,travel",
        "Lunch,150,food",
    ]


def test_save_empty_list_writes_only_header(tmp_path):
    path = tmp_path / "out.csv"
    save_expenses([], path)
    assert path.read_text(encoding="utf-8").splitlines() == [",".join(FIELDS)]


def test_save_overwrites_existing_file(tmp_path):
    path = tmp_path / "out.csv"
    save_expenses(SAMPLE, path)
    save_expenses(SAMPLE[:1], path)
    assert load_expenses(path) == SAMPLE[:1]


def test_save_ignores_extra_keys(tmp_path):
    path = tmp_path / "out.csv"
    save_expenses([{"name": "Tea", "amount": 20, "category": "food", "note": "x"}], path)
    assert path.read_text(encoding="utf-8").splitlines()[0] == "name,amount,category"


def test_save_missing_key_raises(tmp_path):
    with pytest.raises(KeyError):
        save_expenses([{"name": "Tea", "amount": 20}], tmp_path / "out.csv")


def test_save_uses_default_path(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    save_expenses(SAMPLE)
    assert (tmp_path / "expenses.csv").exists()


# load_expenses

def test_round_trip(tmp_path):
    path = tmp_path / "out.csv"
    save_expenses(SAMPLE, path)
    assert load_expenses(path) == SAMPLE


def test_round_trip_special_characters(tmp_path):
    data = [{"name": 'Lunch, "big" ☕', "amount": 12.75, "category": "food\nout"}]
    path = tmp_path / "out.csv"
    save_expenses(data, path)
    assert load_expenses(path) == data


def test_load_missing_file_returns_empty(tmp_path):
    assert load_expenses(tmp_path / "nope.csv") == []


def test_load_empty_file_raises(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="missing columns"):
        load_expenses(path)


def test_load_missing_column_raises(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("name,amount\nTea,20\n", encoding="utf-8")
    with pytest.raises(ValueError, match="category"):
        load_expenses(path)


def test_load_header_only_returns_empty(tmp_path):
    path = tmp_path / "head.csv"
    path.write_text("name,amount,category\n", encoding="utf-8")
    assert load_expenses(path) == []


def test_load_uses_default_path(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    save_expenses(SAMPLE)
    assert load_expenses() == SAMPLE


def test_loaded_data_works_with_expenses_module(tmp_path):
    import expenses

    path = tmp_path / "out.csv"
    save_expenses(SAMPLE, path)
    expenses.expenses.extend(load_expenses(path))
    assert expenses.total() == pytest.approx(220.5)
    assert len(expenses.by_category("food")) == 2
