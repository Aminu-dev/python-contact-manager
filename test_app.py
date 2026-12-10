import pytest
import app


@pytest.fixture
def sample_contacts():
    return [
        {"first_name": "Alice", "last_name": "Smith", "email": "alice@example.com"},
        {"first_name": "Bob", "last_name": "Jones", "email": "bob@example.com"},
    ]


def test_load_contacts_valid(tmp_path):
    tsv_file = tmp_path / "contacts.tsv"
    tsv_file.write_text(
        "first_name\tlast_name\temail\n"
        "Alice\tSmith\talice@example.com\n",
        encoding="utf-8",
    )

    result = app.load_contacts(tsv_file)

    assert result == [
        {"first_name": "Alice", "last_name": "Smith", "email": "alice@example.com"}
    ]


def test_load_contacts_missing_file():
    assert app.load_contacts("does_not_exist.csv") is None


def test_search_users_case_and_whitespace_insensitive(sample_contacts):
    results = app.search_users(sample_contacts, "first_name", "  aLiCe  ")

    assert len(results) == 1
    assert results[0]["email"] == "alice@example.com"


def test_search_users_invalid_field(sample_contacts):
    assert app.search_users(sample_contacts, "phone_number", "555-1234") == []


def test_display_contacts(sample_contacts, capsys):
    app.display_contacts(sample_contacts)
    captured = capsys.readouterr()

    assert "Alice, Smith, alice@example.com" in captured.out
    assert "Bob, Jones, bob@example.com" in captured.out


def test_get_menu_choice_retries_until_valid(monkeypatch):
    inputs = iter(["9", "2"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    assert app.get_menu_choice() == "2"
