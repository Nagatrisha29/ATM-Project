balance = 1000
pin = "1234"
attempts = 3
transactions = []
daily_limit = 5000
withdrawn_today = 0
while attempts > 0:
    entered_pin = input("Enter ATM PIN: ")
    if entered_pin == pin:
        print("PIN verified successfully!")
        break
    else:
        attempts -= 1
        print("Wrong PIN. Attempts left:", attempts)
if attempts == 0:
    print("ATM blocked. Try later.")
else:
    while True:
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction History")
        print("5. Change PIN")
        print("6. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            print("Current Balance:", balance)
        elif choice == "2":
            amount = int(input("Enter deposit amount: "))
            if amount > 0:
                balance += amount
                transactions.append(f"Deposited: {amount}")
                print("Amount Deposited Successfully")
            else:
                print("Invalid amount")
        elif choice == "3":
            amount = int(input("Enter withdraw amount: "))
            if amount <= 0:
                print("Invalid amount")
            elif withdrawn_today + amount > daily_limit:
                print("Daily withdrawal limit exceeded!")
                print("Remaining limit:", daily_limit - withdrawn_today)
            elif amount <= balance:
                balance -= amount
                withdrawn_today += amount
                transactions.append(f"Withdrawn: {amount}")
                print("Please collect your cash")
            else:
                print("Insufficient balance")
        elif choice == "4":
            print("\n--- Transaction History ---")
            if not transactions:
                print("No transactions yet")
            else:
                for t in transactions:
                    print(t)
        elif choice == "5":
            old_pin = input("Enter old PIN: ")

            if old_pin == pin:
                new_pin = input("Enter new PIN: ")
                confirm_pin = input("Confirm new PIN: ")

                if new_pin == confirm_pin:
                    pin = new_pin
                    print("PIN changed successfully!")
                else:
                    print("PIN mismatch. Try again.")
            else:
                print("Incorrect old PIN")
        elif choice == "6":
            print("Thank you for using ATM!")
            break
        else:
            print("Invalid choice")