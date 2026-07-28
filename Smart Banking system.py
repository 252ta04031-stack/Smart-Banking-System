# Smart ATM Management System in Python

balance = 5000
pin = 1234

print("===== Welcome to ATM =====")

user_pin = int(input("Enter your ATM PIN: "))

if user_pin == pin:

    while True:
        print("\nATM Features")
        print("1. Balance Enquiry")
        print("2. Cash Withdrawal")
        print("3. Cash Deposit")
        print("4. Change PIN")
        print("5. Exit")

        option = int(input("Select your option: "))

        if option == 1:
            print("Your account balance is ₹", balance)

        elif option == 2:
            withdraw = int(input("Enter withdrawal amount: "))

            if withdraw <= balance:
                balance = balance - withdraw
                print("Please collect your cash")
                print("Remaining balance: ₹", balance)
            else:
                print("Insufficient balance")

        elif option == 3:
            deposit = int(input("Enter deposit amount: "))
            balance = balance + deposit
            print("Amount deposited successfully")
            print("Current balance: ₹", balance)

        elif option == 4:
            new_pin = int(input("Enter new PIN: "))
            pin = new_pin
            print("PIN changed successfully")

        elif option == 5:
            print("Thank you for using ATM")
            break

        else:
            print("Invalid option")

else:
    print("Incorrect PIN")
