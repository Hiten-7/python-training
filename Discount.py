amt = int(input("Enter Amount : "))
premium = input("yes/no : ")
if amt >= 5000:
    amt = amt*0.8
elif amt>= 3000:
    amt = amt *0.9
else :
    print("No Discount")
if premium == "yes": 
    amt = amt * 0.95

print ("Total Bill : ",amt)