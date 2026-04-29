import json
import os

FILE = "contacts.json"

# Load contacts
def load_contacts():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_contacts(contacts):
    with open(FILE, "w") as f:
        json.dump(contacts, f, indent=4)

def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")

    contacts.append({"name": name, "phone": phone, "email": email})
    save_contacts(contacts)
    print("Contact added successfully!")

def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return

    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c['name']} - {c['phone']} - {c['email']}")

def edit_contact(contacts):
    view_contacts(contacts)
    index = int(input("Enter contact number to edit: ")) - 1

    if 0 <= index < len(contacts):
        contacts[index]["name"] = input("New name: ")
        contacts[index]["phone"] = input("New phone: ")
        contacts[index]["email"] = input("New email: ")

        save_contacts(contacts)
        print("Contact updated!")
    else:
        print("Invalid choice.")

def delete_contact(contacts):
    view_contacts(contacts)
    index = int(input("Enter contact number to delete: ")) - 1

    if 0 <= index < len(contacts):
        contacts.pop(index)
        save_contacts(contacts)
        print("Contact deleted!")
    else:
        print("Invalid choice.")

def main():
    contacts = load_contacts()

    while True:
        print("\n--- Contact Management ---")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            edit_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            break
        else:
            print("Invalid option.")

main()