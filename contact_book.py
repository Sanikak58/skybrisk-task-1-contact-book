from __future__ import annotations
import csv
import os
from dataclasses import dataclass

DATA_FILE = "contacts.txt"
FIELDNAMES = ["name", "phone", "email"]

@dataclass
class Contact:
    name: str
    phone: str
    email: str

def ensure_data_file(path: str):
    if not os.path.exists(path):
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()

def load_contacts(path: str):
    ensure_data_file(path)
    contacts = []
    with open(path, "r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            contacts.append(Contact(row["name"], row["phone"], row["email"]))
    return contacts

def save_all_contacts(path, contacts):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for c in contacts:
            writer.writerow({"name": c.name, "phone": c.phone, "email": c.email})

def add_contact(path):
    print("\n--- Add Contact ---")
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()

    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow({"name": name, "phone": phone, "email": email})

    print("Contact added successfully!")

def view_contacts(path):
    contacts = load_contacts(path)
    if not contacts:
        print("No contacts found.")
        return

    print("\n--- Contact List ---")
    for i, c in enumerate(contacts, 1):
        print(f"{i}. {c.name} | {c.phone} | {c.email}")

def search_contacts(path):
    query = input("Enter search keyword: ").lower()
    contacts = load_contacts(path)

    found = False
    for c in contacts:
        if query in c.name.lower() or query in c.phone or query in c.email.lower():
            print(f"{c.name} | {c.phone} | {c.email}")
            found = True

    if not found:
        print("No matching contact found.")

def delete_contact(path):
    contacts = load_contacts(path)
    view_contacts(path)

    try:
        index = int(input("Enter contact number to delete: ")) - 1
        if 0 <= index < len(contacts):
            removed = contacts.pop(index)
            save_all_contacts(path, contacts)
            print(f"Deleted: {removed.name}")
        else:
            print("Invalid number.")
    except:
        print("Invalid input.")

def update_contact(path):
    contacts = load_contacts(path)
    view_contacts(path)

    try:
        index = int(input("Enter contact number to update: ")) - 1
        if 0 <= index < len(contacts):
            name = input("New name: ")
            phone = input("New phone: ")
            email = input("New email: ")

            contacts[index] = Contact(name, phone, email)
            save_all_contacts(path, contacts)
            print("Contact updated!")
        else:
            print("Invalid number.")
    except:
        print("Invalid input.")

def menu():
    print("\n=== Contact Book ===")
    print("1) Add Contact")
    print("2) View Contacts")
    print("3) Search Contact")
    print("4) Exit")
    print("5) Delete Contact")
    print("6) Update Contact")
    return input("Choose option: ")

def main():
    path = os.path.join(os.path.dirname(__file__), DATA_FILE)
    ensure_data_file(path)

    while True:
        choice = menu()

        if choice == "1":
            add_contact(path)
        elif choice == "2":
            view_contacts(path)
        elif choice == "3":
            search_contacts(path)
        elif choice == "4":
            break
        elif choice == "5":
            delete_contact(path)
        elif choice == "6":
            update_contact(path)
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()