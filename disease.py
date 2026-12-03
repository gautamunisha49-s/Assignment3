#  A health post uses simple rules to decide which patients need care first. Ask for body temperature in
# °F, platelet count, days of fever and whether there is a skin rash (y/n). Convert the temperature to °C
# with C = (F-32) * 5 / 9, then print:

body_tem = float(input("Enter your body temperature:"))
count_platelet = int(input("Enter your platelet:"))
fever_days  = int(input("Enter days of fever:"))
is_skin_rash = input("Do you have any skin rash(y/n):").lower()       #.lower() le chaii if capital ma xa vane ni lower case ma lagxa like: YES xa vane yes vanera bujxa aani manxa

celsius = (body_tem - 32) * 5/9
print(celsius)

if body_tem >= 38 and count_platelet < 100000:
    print("High risk: go to hospital today")

elif body_tem >= 38 and fever_days >=3 or is_skin_rash == True:
    print("MODERATE risk: get a blood test")

elif body_tem >= 37.5:
    print("Mild fever: rest and drink fluids")

else:
    print("No fever")

