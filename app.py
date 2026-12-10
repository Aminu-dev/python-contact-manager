import csv
import sys

def load_contacts(file_path, delimiter="\t"):
    """Load contacts from a delimited CSVfile"""

    try:
        with open(file_path) as csv_data:
            return list(csv.DictReader(csv_data, delimiter=delimiter))
    except FileNotFoundError:
        print(f"ERROR: The file '{file_path}' was not found.")
        return None
    except csv.Error as e:
        print(f"ERROR: Failed to parse CSV file: {e}")
        return None


def search_users(contacts, field, search_value):
    """Return a list of matching records """
    matches = []
    clean_query = search_value.strip().lower()

    for user in contacts:
        try:
            if clean_query == user[field].strip().lower():
                matches.append(user)
        except KeyError:
            print(f"ERROR: The field '{field}' does not exist in the contact data.")
            return []
    return matches


def display_contacts(contacts):
    """Print formatted contacts records"""
    for user in contacts:
        print(f"{user['first_name']}, {user['last_name']}, {user['email']}")


def get_menu_choice():
    """Prompt the user to select an option"""
    prompt = (
        "\n1. Search by first name\n"
        "\n2. Search by last name\n"
        "\n3. Search by email address\n"
        "\n4. Show all contacts\n"
        "Select an option (1-4): "
    )

    choice = input(prompt).strip()

    while choice not in ("1", "2", "3", "4"):
        print("Invalid choice, Try again!")
        choice = input(prompt).strip()

    return choice


def main():
    file_path = "data3_test.csv"
    contacts = load_contacts(file_path)
    if contacts is None:
        sys.exit(1)

    search_again = input("Do you want to search for a user?\n1. Yes\n2. No> ")

    field_map = {
        "1": ("first_name", "What is the user's first name? "),
        "2": ("last_name", "What is the user's last name? "),
        "3": ("email", "What is the user's email? "),
    }

    while search_again == "1":
        choice = get_menu_choice()

        if choice in field_map:
            field, question = field_map[choice]
            query = input(question)
            results = search_users(contacts, field, query)

            if results:
                display_contacts(results)
            else:
                print("User not found.")

        elif choice == "4":
            display_contacts(contacts)

        search_again = input("\nSearch again?\n1. Yes\n2. No\n> ").strip()
    print("Thank you!")


if __name__ == "__main__":
    main()