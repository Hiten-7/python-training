night = str(input("Enter yes if Night else no : "))
travel_distance = int(input("Enter distance in Km : "))
fare = 0

if travel_distance<= 5:
    fare = 5*50
elif travel_distance<=10:
    fare = 5*50 + 5*40
else :
    fare = 5*50 + 5*40 + (travel_distance-10)*30

if night == "yes":
    fare =  fare*1.2

print(fare)