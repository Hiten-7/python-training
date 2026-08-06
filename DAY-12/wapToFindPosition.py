lst = [5,7,2,6,9,3,1]
pos = 0
key = 5


if key in lst:
    for i in range(len(lst)):
        if lst[i] == key:
            True
        else :
            pos = pos+1
    print(pos)
else :
    print("False")