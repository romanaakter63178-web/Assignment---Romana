x=float(input("enter the value of x: "))
y=float(input("enter the value of y: "))

if x>0 and y>0:
    print("the point is in the 1st quadrant")
elif x<0 and y>0:
    print("the point is in the 2nd quadrant")
elif x<0 and y<0:
    print("the point is in the 3rd quadrant")
else:
    print("the point is in the 4th quadrant")