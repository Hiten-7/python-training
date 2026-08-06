flag = 0
for i in range(3):
    password = input("Enter your password")

    if password == "333":
        print("login succssful")
        flag = 1
        break
    else :
        print("Wrong password")
if not flag:
    print("account locked")