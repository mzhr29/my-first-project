# Grade classifier

text = input("Enter scores like [90,85,70]: ")

# remove the brackets and split by comma
text = text.replace("[", "")
text = text.replace("]", "")
parts = text.split(",")

scores = []
for p in parts:
    scores.append(float(p))

# list to store score and grade
results = []

for score in scores:
    if score >= 90:
        grade = "A"
    elif score >= 80:
        grade = "B"
    elif score >= 70:
        grade = "C"
    elif score >= 60:
        grade = "D"
    else:
        grade = "F"
    results.append([score, grade])

# print everything
for r in results:
    print("Score:", format(r[0], ".1f"), "Grade:", r[1])
