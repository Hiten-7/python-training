avail = 0
seats = int(input("seats required : "))
vip = input("Enter VIP Status (yes/no) : ")

if vip == "yes" or seats<=avail:
    print("ticket Confirmed")
else :
    print("Waiting.....")