# BMI calculator

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

# bmi formula
bmi = weight / (height * height)

# check the category
if bmi < 18.5:
    result = "Underweight"
elif bmi < 25:
    result = "Normal weight"
elif bmi < 30:
    result = "Overweight"
else:
    result = "Obese"

print("Your BMI is:", round(bmi, 1))
print("You are:", result)
