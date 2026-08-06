def find(lst,target):
    low = 0
    high = len(lst)-1

    while low<high:
        mid = low+(high-low)//2
        if lst[low]<=lst[mid]:
            if lst[low]<=target<=lst[mid]:
                high = mid
            else :
                low = mid+1
        else:
            if lst[mid]<target<=lst[high]:
                low = mid+1
            else:
                high = mid
    return low

if __name__ == "__main__":
    lst = [40,50,10,20,30]
    target = 20
    ans = find(lst,target)
    print(ans)