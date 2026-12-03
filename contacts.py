import sqlite3
import re

#Connect to the database
connection = sqlite3.connect("contacts.db")
cursor = connection.cursor()

#create the contacts table
cursor.execute("CREATE TABLE IF NOT EXISTS Contacts (ContactID INTEGER PRIMARY KEY AUTOINCREMENT, FullName TEXT,PhoneNumber TEXT, Email TEXT,"
               " Category TEXT)")

connection.commit()

#Function to add a new contact
def add_contact():
    print("\n--- Add Contact ---")

    full_name = input("Enter full name: ").strip()
    phone_number = input("Enter phone number: ").strip()
    email = input("Enter email: ").strip()
    category = input("Enter category (Family/Friend/Work): ").strip()

    #Validate full name
    if not re.fullmatch(r"[A-Za-z ]{2,}", full_name):
        print("Error: Full name must contain only letters and spaces, with at least 2 characters.")
        return

    # Validate phone number
    if not re.fullmatch(r"\d{11}", phone_number):
        print("Error: Phone number must contain exactly 11 digits.")
        return

    # Validate email
    if not re.fullmatch(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$", email):
        print("Error: Please enter a valid email address.")
        return

    # Validate category
    if category not in ["Family", "Friend", "Work"]:
        print("Error: Category must be Family, Friend, or Work.")
        return

    # Insert contact into database
    cursor.execute("""
    INSERT INTO Contacts (FullName, PhoneNumber, Email, Category)
    VALUES (?, ?, ?, ?)
    """, (full_name, phone_number, email, category))

    connection.commit()

    print("Contact added successfully.")


# Function to update a contact's phone number
def update_phone():
    print("\n--- Update Phone Number ---")

    contact_id = input("Enter ContactID: ").strip()

    if not contact_id.isdigit():
        print("Error: ContactID must be a number.")
        return

    new_phone = input("Enter new phone number: ").strip()

    # Validate new phone number
    if not re.fullmatch(r"\d{11}", new_phone):
        print("Error: Phone number must contain exactly 11 digits.")
        return

    # Check if contact exists
    cursor.execute(
        "SELECT * FROM Contacts WHERE ContactID = ?",
        (contact_id,)
    )

    contact = cursor.fetchone()

    if contact is None:
        print("Error: Contact not found.")
        return

    # Update only the phone number
    cursor.execute(
        "UPDATE Contacts SET PhoneNumber = ? WHERE ContactID = ?",
        (new_phone, contact_id)
    )

    connection.commit()

    print("Phone number updated successfully.")


# Function to delete a contact
def delete_contact():
    print("\n--- Delete Contact ---")

    try:
        contact_id = int(input("Enter ContactID: ").strip())
    except ValueError:
        print("Error: ContactID must be a number.")
        return

    # Check if contact exists
    cursor.execute(
        "SELECT * FROM Contacts WHERE ContactID = ?",
        (contact_id,)
    )

    contact = cursor.fetchone()

    if contact is None:
        print("Error: Contact not found.")
        return

    # Delete the contact
    cursor.execute(
        "DELETE FROM Contacts WHERE ContactID = ?",
        (contact_id,)
    )

    connection.commit()

    print("Contact deleted successfully.")


# Function to search contacts by category
def search_by_category():
    print("\n--- Search by Category ---")

    category = input("Enter category (Family/Friend/Work): ").strip()

    # Validate category
    if category not in ["Family", "Friend", "Work"]:
        print("Error: Category must be Family, Friend, or Work.")
        return

    # Retrieve contacts in the selected category
    cursor.execute(
        "SELECT * FROM Contacts WHERE Category = ?",
        (category,)
    )

    contacts = cursor.fetchall()

    if not contacts:
        print("No contacts found.")
        return

    print("\nContacts found:")
    print("-" * 70)

    for contact in contacts:
        print(
            f"ID: {contact[0]} | "
            f"Name: {contact[1]} | "
            f"Phone: {contact[2]} | "
            f"Email: {contact[3]} | "
            f"Category: {contact[4]}"
        )

    print("-" * 70)


# Main menu
while True:
    print("\n===== CONTACT MANAGEMENT SYSTEM =====")
    print("1. Add Contact")
    print("2. Update Phone")
    print("3. Delete Contact")
    print("4. Search by Category")
    print("5. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_contact()

    elif choice == "2":
        update_phone()

    elif choice == "3":
        delete_contact()

    elif choice == "4":
        search_by_category()

    elif choice == "5":
        print("Thank you for using the Contact Management System.")
        break

    else:
        print("Invalid choice. Please select 1 to 5.")


# Close the database connection
connection.close()
