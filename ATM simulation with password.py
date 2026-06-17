def check_balance(balance):
    print("Current Balance =", balance)

def deposit(balance):
    try:
        amount = float(input("Enter deposit amount: "))
        print("Balance before deposit =", balance)

        if amount <= 0:
            print("Deposit amount should be greater than 0.")
        else:
            balance = balance + amount
            print("Balance after deposit =", balance)

    except ValueError as e:
        print(e)

    return balance

def withdraw(balance):
    try:
        amount = float(input("Enter withdraw amount: "))
        print("Balance before withdraw =", balance)

        if amount > balance:
            print("Insufficient Balance Error!")
        else:
            balance = balance - amount
            print("Balance after withdraw =", balance)

    except ValueError as e:
        print(e)

    return balance


# Password Authentication
password = "1234"
attempts = 0

while attempts < 3:
    entered_password = input("Enter ATM Password: ")

    if entered_password == password:
        print("Login Successful")

        balance = float(input("Enter initial balance: "))

        while True:
            print("\n1. Check Balance")
            print("2. Deposit Money")
            print("3. Withdraw Money")
            print("4. Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                check_balance(balance)

            elif choice == 2:
                balance = deposit(balance)

            elif choice == 3:
                balance = withdraw(balance)

            elif choice == 4:
                print("Thank you")
                break

            else:
                print("Invalid choice")

        break

    else:
        attempts += 1
        print("Incorrect Password")
        print("Attempts Left =", 3 - attempts)

if attempts == 3:
    print("Account Blocked! Maximum Attempts Reached")