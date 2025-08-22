# Simple Contact Book
FILE = "contacts.txt"

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":   # Add
        name = input("Enter name: ").strip()
        phone = input("Enter phone: ").strip()
        with open(FILE, "a") as f:
            f.write(name + "," + phone + "\n")
        print("Contact saved!")

    elif choice == "2":  # View
        try:
            with open(FILE, "r") as f:
                print("\nContacts:")
                lines = f.readlines()
                if not lines:
                    print("No contacts yet!")
                else:
                    for line in lines:
                        print(line.strip())
        except FileNotFoundError:
            print("No contacts yet!")

    elif choice == "3":  # Search
        search = input("Enter name to search: ").strip().lower()
        try:
            found = False
            with open(FILE, "r") as f:
                for line in f:
                    name, phone = line.strip().split(",")
                    if search in name.lower():
                        print("Found:", name, "-", phone)
                        found = True
            if not found:
                print("No contact found!")
        except FileNotFoundError:
            print("No contacts yet!")

    elif choice == "4":  # Exit
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
