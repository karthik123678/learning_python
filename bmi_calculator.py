weight = float(input("Enter your weight in kg:"))
height_cm = float(input("Enter the height in cm:"))

height_ma = height_cm/100
bmi = weight/(height_ma**2)

print(f"Your BMI is:{bmi:.2f}")

if bmi < 18.5:
    print("Category:Underweight")
elif bmi <25:
    print("Category: Healthy weight")
elif bmi < 30:
    print("Category: Overweight")