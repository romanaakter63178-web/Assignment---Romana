real_pass = int(input("Input Actual Password: "))
i=0
while i<3:
    up = int(input("Input User Password: "))
    if up == real_pass:
        print("Unlocked")
        break
    i=i+1
if i==3:
    print("Account Locked")

    