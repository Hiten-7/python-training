import math
lst = eval(input("Enter a list : "))
max,smax=lst[0],lst[0]
min,tmin,smin = math.inf,math.inf,math.inf
for i in lst:
    if i>max:
        smax = max
        max = i
    else :
        if i > smax:
            smax = i

    if i<min:
        tmin = smin
        smin = min
        min = i
    elif i<smin:
        tmin = smin
        smin = i
    elif i < tmin:
        tmin = i
print(max,smax)
print(min,smin,tmin)
print(smax,tmin)