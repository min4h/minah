from database import create_tables
import banking

# create tables first
create_tables()

while True:
    print("----- BANKING SYSTEM -----")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Search Account")
    print("6. Delete Account")
    print("7. Transaction History")
    print("8. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        banking.create_account()
    elif choice == "2":
        banking.deposit()
    elif choice == "3":
        banking.withdraw()
    elif choice == "4":
        banking.check_balance()
    elif choice == "5":
        banking.search_account()
    elif choice == "6":
        banking.delete_account()
    elif choice == "7":
        banking.transaction_history()
    elif choice == "8":
        print("Thank you!")
        break
    else:
        print("Invalid choice!\n")
        