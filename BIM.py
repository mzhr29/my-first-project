#input
weight = int(input("Enter your weight in KG: "))
height = float(input("Enter your height in meters: "))

#calculations
bmi = weight / (height ** 2)

#output
print(f"Your BMI is: {bmi: .2f}")

