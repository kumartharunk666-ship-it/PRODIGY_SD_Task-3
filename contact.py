import json
import os

CONTACTS_FILE = "contacts.json"


def load_contacts():
    """Load contacts from a JSON file."""
    if os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "r") as file:
            return json.load(file)
    return []


def save_contacts(contacts):
    """Save contacts to a JSON file."""
    with open(CONTACTS_FILE, "w") as file:
        json.dump(contacts, file, indent=4)



def add_contact(contacts):
    """Add a new contact."""
    name = input("Enter name: ").strip()
    phone = input("Enter phone number: ").strip()
    email = input("Enter email address: ").strip()

    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    save_contacts(contacts)
    print(f"\n✅ Contact '{name}' added successfully!\n")


def view_contacts(contacts):
    """Display all contacts."""
    if not contacts:
        print("\nNo contacts found.\n")
        return

    print("\n--- Contact List ---")
    for i, contact in enumerate(contacts, 1):
        print(f"{i}. {contact['name']} - {contact['phone']} - {contact['email']}")
    print()


def edit_contact(contacts):
    """Edit an existing contact."""
    view_contacts(contacts)
    if not contacts:
        return

    try:
        index = int(input("Enter the number of the contact to edit: ")) - 1
        if 0 <= index < len(contacts):
            contact = contacts[index]
            print(f"\nEditing contact: {contact['name']}")
            contact["name"] = input(f"New name ({contact['name']}): ") or contact["name"]
            contact["phone"] = input(f"New phone ({contact['phone']}): ") or contact["phone"]
            contact["email"] = input(f"New email ({contact['email']}): ") or contact["email"]
            save_contacts(contacts)
            print("\n✅ Contact updated successfully!\n")
        else:
            print("Invalid contact number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_contact(contacts):
    """Delete a contact."""
    view_contacts(contacts)
    if not contacts:
        return

    try:
        index = int(input("Enter the number of the contact to delete: ")) - 1
        if 0 <= index < len(contacts):
            deleted = contacts.pop(index)
            save_contacts(contacts)
            print(f"\n🗑️ Contact '{deleted['name']}' deleted successfully!\n")
        else:
            print("Invalid contact number.")
    except ValueError:
        print("Please enter a valid number.")



def main():
    contacts = load_contacts()

    while True:
        print("=== Contact Management System ===")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Choose an option (1–5): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            edit_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Goodbye! 👋")
            break
        else:
            print("Invalid option. Please try again.\n")


if __name__ == "__main__":
    main()
