base = int(input("Base Price : "))
demand = input("Demand (high/low) : ")
weekend = input("Weekend(yes/no) : ")

if demand == "high" and weekend == "yes":
    base = base*1.3
elif demand == "High":
    base = base*1.2
elif weekend == "yes":
    base = base*1.1

print("Final price",base)