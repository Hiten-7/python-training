amount= int(input("Enter Amount: "))
LocationMatch = str(input("yes/no"))
Transactions = int(input("Enter no of transactions"))

if amount>50000 and LocationMatch == "no":
    print("fraud")
elif Transactions>3:
    print("Fraud")
elif Transactions<3 and LocationMatch == "yes":
    print("FINE")


