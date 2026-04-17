accounts = {}
def create_account():
    acc_no = int(input("Enter Account Number: "))
    name = input("Enter Name: ")
    acc_type = input("Enter Account Type (Savings/Current): ")
    balance = float(input("Enter Balance: "))
    accounts[acc_no] = {
        "name": name,
        "type": acc_type,
        "balance": balance
    }
    print("Account created successfully!")
def view_accounts():
    if not accounts:
        print("No accounts found.")
    else:
        print("\n--- Account Details ---")
        for acc_no, details in accounts.items():
            print(f"Acc No: {acc_no}, Name: {details['name']}, "
                  f"Type: {details['type']}, Balance: ₹{details['balance']}")
while True:
    print("\n1. Create Account\n2. View Accounts\n3. Exit")
    ch = input("Enter choice: ")
    if ch == "1":
        create_account()
    elif ch == "2":
        view_accounts()
    elif ch == "3":
        break
    else:
        print("Invalid choice")