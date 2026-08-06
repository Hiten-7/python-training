n = int(input("Enter last Range"))
SUM = 0
for i in range(2,n+1):
    for j in range(2,(i//2)+1):
        if i%j == 0 :
            break
    else :
        SUM = SUM+i
        print(i)
print("sum",SUM)