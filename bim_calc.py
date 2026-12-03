# Ask for weight in kg and height in cm. Convert the height to metres and 
# print the Body Mass Index: BMI = weight ÷ height² (use **). Round to 1 decimal.

weight = float(input("Enter weight in kg:"))
height = float(input("Enter height in cm:"))

meter = height / 100
print("height in m:", meter)

body_mass_index = weight / (meter**2)
print(f"The BIM is: {body_mass_index: .1f}")