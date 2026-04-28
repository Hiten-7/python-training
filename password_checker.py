password = str(input("Enter a password"))
hasUpper = False
hasDigits = False
hasSymbol = False
hasLen = len(password)>8
for i in password:
    if i.isupper():
        hasUpper = True
    if i.isdigit():
        hasDigits = True
    if i.isalpha():
        hasSymbol = True

if hasLen and hasSymbol and hasDigits and hasUpper :
    print("strong")
else :
    print("weak")