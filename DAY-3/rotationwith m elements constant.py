lst = eval(input("Enter a list : "))
k = int(input("Enter rotations : "))
m = int(input("Enter no of elements to be constant : "))

lst1 = lst[m:]
lst2 = lst[:m]

for i in range(k):
    item = lst1.pop()
    lst1.insert(0,item)
print(lst2+lst1)