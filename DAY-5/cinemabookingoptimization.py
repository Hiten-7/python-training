lst = eval(input("Enter 0 or 1: "))
c = 0,max = 0
for i in lst:
    if i ==0:
        c+=1
    else:
        if c>max:
            max = c
        count = 0
if c>max:
    max = count

print(max)