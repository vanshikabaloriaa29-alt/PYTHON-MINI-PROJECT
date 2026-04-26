balance=100000
transactions=[]

def check_balance():
    print(f"Your current balance is: ₹{balance}")
    
def deposit():
    global balance
    amt= int(input("Enter AMOUNT to deposit:"))
    
    if amt<=0:
        print("❌ Invalid amount!! Please enter a value greater than 0.")
        return
    
    balance+=amt
    transactions.append(f"Deposited ₹{amt}")
    print(f"✅ Deposit successful!! New balance : ₹{balance} ")
    
def withdraw():
    global balance
    amt=int(input("Enter amount to withdraw:"))
        
    if amt>balance:
        print("❌ Insufficient balance")
    elif amt<=0:
        print("Invalid amount🙅🏻")
    else:
        balance-=amt
        transactions.append(f"Withdrawn ₹{amt}")
        print(f"Withdrawal successful!! Remaining balance : ₹{balance}")
        
def show_transactions():
    print("\n--- Transaction History ---")
    
    if not transactions:
        print("No transactions yet.")
    else:
        for i, t in enumerate(transactions, start=1):
            print(f"{i}. {t}")
    
    print(f"\nCurrent Balance: ₹{balance}")
    