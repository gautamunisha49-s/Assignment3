# Ask for the units of electricity used in a month. The rate is Rs 9.5 per unit and there
#  is a fixed service charge of Rs 30. Print the energy cost and the total bill. (Sample rate for practice.)

units = float(input("Enter units of electricity used in a month: "))
rate = 9.5
service_charge = 30

energy_cost = units *rate
print("Total energy cost is:", energy_cost)

total_bill = energy_cost + service_charge
print("Total bill is:", total_bill)

