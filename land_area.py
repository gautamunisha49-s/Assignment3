# 1 ropani = 16 ana = 5,475 sq ft, so 1 aana = 342.25 sq.ft, ask for the length and breadth of a plot in feet, and print its area in square feet, ropani and aana 

length = float(input("Enter length of land:"))
breadth = float(input("Enter breadth of land:"))

area = length*breadth
print("Area of land is:", area)

#1 sq ft(area)= 1/342.25 aana 

# 1 ropani = 16 aana 

area_anna = area/342.25
print("Area of anna:", area_anna)

ropani_area = area_anna*16
print("Area of ropani:", ropani_area)
