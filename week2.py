acc=[]
while True:
    print("\n=== Smart Banking Management System ===")
    print("1. Create Account")
    print("2. View Accounts")
    print("3. Exit")
    choice = input("Enter your choice (1-3): ")
    if choice == "1":
        name = input("Enter Account Holder Name: ")
        type = input("Enter Account Holder Type: ")
        balance = float(input("Enter Account Balance: "))
        acc.append((name,type,balance))
        print("Account created successfully!")
    elif choice == "2":
        if len(acc) == 0:
            print("No accounts available.")
        else:
            print("\n--- Account Holders List ---")
            for i, acc in enumerate(acc, start=1):
                print(acc[0])

    elif choice == "3":
        print("Exiting system. Thank you!")
        break

    else:
        print("Invalid choice. Please try again.")