import time

customers_file = "customers.txt"
transactions_file = "transactions.txt"

while True:
    print("\n--- Banking System ---")
    print("1. Add Customer")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. View Customers")
    print("5. Exit")

    choice = input("Enter choice: ")

    # Add Customer
    if choice == "1":
        name = input("Enter name: ")
        acc = input("Enter account number: ")
        bal = input("Enter initial balance: ")

        with open(customers_file, "a") as f:
            f.write(name + "," + acc + "," + bal + "\n")
        print("Customer added!")

    # Deposit
    elif choice == "2":
        acc = input("Enter account number: ")
        amount = float(input("Enter deposit amount: "))

        try:
            lines = []
            with open(customers_file, "r") as f:
                for line in f:
                    name, ac, bal = line.strip().split(",")
                    if ac == acc:
                        bal = str(float(bal) + amount)
                        print("Deposited! New balance:", bal)
                        with open(transactions_file, "a") as t:
                            t.write(time.ctime() + " | " + acc + " | Deposit " + str(amount) + " | Balance " + bal + "\n")
                    lines.append(name + "," + ac + "," + bal + "\n")

            with open(customers_file, "w") as f:
                f.writelines(lines)
        except FileNotFoundError:
            print("No customers yet!")

    # Withdraw
    elif choice == "3":
        acc = input("Enter account number: ")
        amount = float(input("Enter withdrawal amount: "))

        try:
            lines = []
            success = False
            with open(customers_file, "r") as f:
                for line in f:
                    name, ac, bal = line.strip().split(",")
                    if ac == acc:
                        bal = float(bal)
                        if bal >= amount:
                            bal -= amount
                            print("Withdrawn! New balance:", bal)
                            with open(transactions_file, "a") as t:
                                t.write(time.ctime() + " | " + acc + " | Withdraw " + str(amount) + " | Balance " + str(bal) + "\n")
                        else:
                            print("Insufficient balance!")
                        success = True
                    lines.append(name + "," + ac + "," + str(bal) + "\n")

            if success:
                with open(customers_file, "w") as f:
                    f.writelines(lines)
            else:
                print("Account not found!")

        except FileNotFoundError:
            print("No customers yet!")

    # View Customers
    elif choice == "4":
        try:
            with open(customers_file, "r") as f:
                print("\n--- Customers ---")
                print(f.read())
        except FileNotFoundError:
            print("No customers yet!")

    # Exit
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
