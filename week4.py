accounts = {}
def create_account():
    try:
        acc_no = int(input("Enter Account Number: "))
        if acc_no in accounts:
            print("Account already exists!")
            return
        name = input("Enter Name: ")
        acc_type = input("Enter Account Type (Savings/Current): ")
        if acc_type not in ["Savings", "Current"]:
            print("Invalid account type!")
            return
        balance = float(input("Enter Balance: "))
        if balance < 0:
            print("Balance cannot be negative!")
            return
        accounts[acc_no] = {
            "name": name,
            "type": acc_type,
            "balance": balance
        }
        print("Account created successfully!")
    except ValueError:
        print("Invalid input! Please enter correct values.")
def view_accounts():
    for acc_no, d in accounts.items():
        print(acc_no, d)
while True:
    print("\n1. Create\n2. View\n3. Exit")
    ch = input("Choice: ")
    if ch == "1":
        create_account()
    elif ch == "2":
        view_accounts()
    elif ch == "3":
        break