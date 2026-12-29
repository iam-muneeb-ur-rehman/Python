"""Body mass index and its category."""

weight_kg, height_m = 70, 1.75
bmi = weight_kg / height_m ** 2

if bmi < 18.5:
    category = "underweight"
elif bmi < 25:
    category = "normal"
elif bmi < 30:
    category = "overweight"
else:
    category = "obese"

print(f"BMI {bmi:.1f}: {category}")
