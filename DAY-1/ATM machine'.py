Balance = 10000
amount = int(input("Enter amount : "))

if Balance >= amount:
    Balance = Balance-amount
    if Balance >=1000:
        print("Transaction successful , Balance : ",Balance)
    else :
        print("Transaction Failed , Minimum balance violation")
        Balance = Balance+amount
else :
    print("Insufficient Balance")