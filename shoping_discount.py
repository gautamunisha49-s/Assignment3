# Ask for the price of one T-shirt, the quantity and the discount percentage. Print the total price, the
# discount amount, the amount to pay and how much was saved.

price = float(input("Enter the price of one T-shirt: "))
qty = int(input("Enter the quantity: "))
discount_percent = float(input("Enter the discount percentage: "))

# total price before discount
total_price = price * qty

# discount amount
discount_amount = total_price * (discount_percent / 100)

amount_to_pay = total_price - discount_amount

print("Total price:", total_price)
print("Discount amount:", discount_amount)
print("Amount to pay:", amount_to_pay)
print("You saved:", discount_amount)
