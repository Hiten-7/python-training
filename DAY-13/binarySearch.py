lst = []
key = int(input())
l = 0
r = len(lst)
while l<r:
    mid = l+(r-1)//2
    if lst[mid] == key:
        print(mid+1)
    elif lst[mid]<key:
        l = mid+1
    else :
        r = mid-1
