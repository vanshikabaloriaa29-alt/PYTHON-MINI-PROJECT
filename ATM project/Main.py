from ATM_functions import *
while True:
    print("\n---ATM MENU---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transaction History")
    print("5. Exit....")
    
    choice = input("Enter your choice:")
    
    if choice=="1":
        print("\n🔍 Checking your BALANCE....")
        check_balance()
    elif choice=="2":
        print("\n💰 Deposit Selected")
        deposit()
    elif choice=="3":
        print("\n💸 Withdraw Selected")
        withdraw()
    elif choice=="4":
        print("\n📜 Fetching transaction HISTORY....")
        show_transactions()
    elif choice=="5":
        print("THANK YOU for using our ATM service. Visit again!!🙏🏻")
        break
    else:
        print("❌ Oops!! That option doesn't exist. ")
        print("👉 Please ENTER a valid choice(1-5).")
        
    