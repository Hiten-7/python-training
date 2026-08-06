tray = int(input("Enter your choice: "))
total_price = 0
items = 0

print("----VENDING MACHINE----")
print("SELECT YOU CHOICE")
print("Choose 1 for Snacks")
print("Choose 2 for Beverages")
print("Choose 3 for Choclate")
print("Enter 0 to exit")

match(tray):
    case 1:
        print("Select Snack")
        print("a. Lays :- 25rs")
        print("b. Uncle Chips :- 25rs")
        print("c. Doritos :- 25rs")

        snack_choice= int(input("enter choice"))
        match(snack_choice):
            case a :
                 

