num=int(input("Enter a number: "))
rnum = 0
while num>0:
    last_digit = num%10
    rnum=rnum*10+last_digit
    num=num//10
print(rnum)
    