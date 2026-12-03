# Ask for the trip distance (km), the bike's mileage (km per litre) and the petrol price per litre. Print the
# petrol needed, the cost of the trip, and the cost of the return trip.

trip_distance = float(input("Enter the trip distance(km):"))
bike_mileage = float(input("Enter bike mileage(km per litre):"))
petrol_price = int(input("Enter perrol price per litre:"))

# 20km
# 15km per liter 
# 200
# 20/15
# 1.45lts, 1 lts = 200 345*2

petrol_need = trip_distance / bike_mileage
print("Petrol needed:", petrol_need)

cost_of_trip = petrol_need * petrol_price
print("Total cost of the trip:", cost_of_trip)

return_trip = cost_of_trip*2
print("Total return trip is:", return_trip)
