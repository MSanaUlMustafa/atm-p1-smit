#  STORED DATA 
stored_name = "Sani"
stored_pin = "9090"

#  ACCOUNT DATA 
balance = 100000.0
last_transaction = "No transactions yet"

#  FUNCTIONS 

def credential_check():
    attempts = 0  
    
    # Loop runs as long as attempts are less than 3
    while attempts < 3:
        print("\n--- LOGIN (Attempt " + str(attempts + 1) + " of 3) ---")
        user_name = input("Enter Name: ")
        user_pin = input("Enter PIN: ")
        
        if user_name == stored_name and user_pin == stored_pin:
            print("Login Successful! Welcome, " + stored_name)
            return True 
        else:
            attempts = attempts + 1 
            print("Invalid credentials.")
    
    return False # If loop finishes without a match, return False

def check_balance():
    print("\nYour current balance is: " + str(balance))

def mini_statement():
    print("\n--- Last Transaction ---")
    print(last_transaction)

def withdraw_cash():
    global balance, last_transaction
    amount = float(input("Enter amount to withdraw: "))
    if amount > balance:
        print("Error: Insufficient funds.")
    elif amount <= 0:
        print("Error: Invalid amount.")
    else:
        balance = balance - amount
        last_transaction = "Withdrew: " + str(amount)
        print("Withdrawal successful!")

def fast_cash():
    global balance, last_transaction
    print("\n1) 1000\n2) 5000\n3) 10000\n4) 20000")
    choice = input("Select option: ")
    
    selected_amount = 0
    if choice == "1":
        selected_amount = 1000
    elif choice == "2":
        selected_amount = 5000
    elif choice == "3":
        selected_amount = 10000
    elif choice == "4":
        selected_amount = 20000

    if selected_amount > 0 and selected_amount <= balance:
        balance = balance - selected_amount
        last_transaction = "Fast Cash: " + str(selected_amount)
        print("Please take your cash.")
    else:
        print("Invalid choice or insufficient funds.")

#  MAIN PROGRAM

if credential_check():
    is_running = True
    while is_running:
        print("\n--- ATM MENU ---")
        print("1) Current Balance")
        print("2) Mini Statement")
        print("3) Withdraw Cash")
        print("4) Fast Cash")
        print("5) Exit")
        
        user_choice = input("Choose an option: ")
        
        if user_choice == "1":
            check_balance()
        elif user_choice == "2":
            mini_statement()
        elif user_choice == "3":
            withdraw_cash()
        elif user_choice == "4":
            fast_cash()
        elif user_choice == "5":
            print("Thanks for using. Goodbye!")
            is_running = False
        else:
            print("Invalid choice.")