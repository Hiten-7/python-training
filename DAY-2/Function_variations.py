# No argument and No return functions

# def greet():
#     print("Hello")
#
# greet()
#

#No return with argument


# def greet(name):
#     print("Hello ,", name,)
#     # print("Hello ,", name, sep="@")
#
# greet("jack")

# with return and no arguments

# def greet():
#      return "jack"
# name = greet()
# print(name)

# with arguments and return
def greet(name):
    return "Good morning " + name

name = greet("jack")
print(name)