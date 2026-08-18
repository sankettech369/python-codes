account ={
    "name": "Sanket",
    "pin": "6330",
    "balance": 10000
}

print("===== MINI ATM =====")

pin = input("Enter your pin: ")

if pin == account["pin"]:
    
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposite Money")
        print("3. Withdraw Money")
        print("4. Account Details")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Your balance is:", account["balance"])

        elif choice == "2":
            amount = int(input("Enter Amout to Deposite:"))

            if amount > 0:
                account["balance"] += amount
                print("Amount Deposited Successfully!")
                print("Your new balance is:", account["balance"])

            else:
                print("Invalid amount")

        elif choice == "3":
            amount = int(input("Enter Amount to Withdraw:"))

            if amount<=0:
                print("Invalid amount")

            elif amount > account["balance"]:
                print("Insufficient balance")

            else:
                account["balance"] -= amount
                print("please collect your cash")
                print("Remaining balance:", account["balance"])

        elif choice == "4":
            print("\nAccount Holder Name:", account["name"])
            print("Account Balance:", account["balance"])

        elif choice == "5":
            print("Thank you for using the ATM")
            break

        else:
            print("Invalid choice. Please try again.")


else:
    print("Invalid pin. Access denied.")








