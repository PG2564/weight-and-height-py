height = int(input("enter your hieght in cm:"))
weight=int(input("enter your weight in kg:"))

BMI = (weight)/(height/100)**2

print("your BMInis:", BMI)

if BMI<18.9:
    print("your are underweight!")
elif BMI<24.9:
    print("you are healthy!")
elif BMI<24.9:
    print("you are overweight!")
elif BMI<34.9:
    print("you are obese!")
else:
    print("you are severely obese!")
