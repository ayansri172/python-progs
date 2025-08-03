# Python weight converter

weight =  float(input("Enter your weight: "))
unit = input("Kilograms or Ton? (K or T):")

if unit == "K":
    weight = weight * 2.205
    unit = "Ton."
elif unit == "T":
    weight = weight / 2.205
    unit = "Kgs."
else:
    print(f"{unit} was not valid")

print(f"Your weit is: {weight} {unit}")