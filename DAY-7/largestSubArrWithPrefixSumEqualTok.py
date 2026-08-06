lst = eval(input("Enter list"))
k = int(input("Enter a number"))

max =0
sum = 0
d = {}

for i in range(len(lst)):
    sum +=lst[i] 
    if d.get(sum-k)!=None:
        l = i-d.get(sum-k)
        if max<1:
            max = l

    d[sum] = i
print(max)
# 1,2,3,-2,5 