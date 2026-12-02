print("Welcome to our Service")

Account_balance = 10000
print("Account Balance:", Account_balance)

Amount=int(input("Enter the Withdrawal Amount:"))

if Amount % 100==0:
    
    if(Amount <= Account_balance):
        Remaining_Balance=Account_balance-Amount
        print("Accepted")
        print("Balance:",Remaining_Balance)
    else:
        print("Insufficient Balance")
else:
    print("Enter the amount in multiple of 100")