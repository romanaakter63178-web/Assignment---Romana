height = float(input("Enter a number in foot: "))
weight = float(input("Enter a number in Kg: "))
m_height = height * 0.3048
BMI = weight/(m_height**2)
if BMI<18.5:
    print("Underweight")
elif BMI<24.9:
    print("Normal")
elif BMI<29.9:
    print("Overweight")
else:
    print("obese")