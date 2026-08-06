#call by value for immutable datatypes(int , float, string)
# def update(v):
#     v=10
#     print(v)
#
# v= 5
# update(v)
# print(v)



#call by refernce for mutable data types(list dictionary sets)
def update(lst):

    lst[0]=21

lst = [10,20,30,40,50]
update(lst)
print(lst)