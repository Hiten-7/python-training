lst = eval(input("Enter a list : "))
k = int(input("Enter k : "))

# lst = lst[k:]+lst[:k]
# print(lst)]


for i in range(k):
    item = lst.pop()
    lst.insert(0,item)
print(lst)