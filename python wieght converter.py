# Python weight converter

weight = float(input("Enter your weight"))
unit = input("Kilograms or Pounds? (k or L):")

if unit == "k":
    weight = weight * 2.205
    unit = "Lbs."
elif unit =="L":
    weight = weight / 2.205
    unit = "kgs."
else:
    print(f"{unit} was not valid")

print(f"Your weight is:{round(weight,1)}{unit}")