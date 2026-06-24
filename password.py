password = input("Enter password: ")

num = False
alpha = False

for i in password:
    if i.isdigit():
        num = True
    if i.isalpha():
        alpha = True

if len(password) >= 8 and num and alpha:
    print("Strong Password")
else:
    print("Weak Password")