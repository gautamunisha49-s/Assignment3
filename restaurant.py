# Q1: Three friends eat at a restaurant in Pokhara: 2 plates of momo (Rs 180 each), 1 Thakali set (Rs 450)
# and 3 lassi (Rs 120 each). The restaurant adds a 10% service charge, then 13% VAT on (subtotal +
# service charge). The friends split the bill equally and pay with Rs 500 notes.
# Store every price and quantity in a variable, then calculate and print:
# 1. the subtotal, service charge, VAT and grand total (2 decimal places);
# 2. the amount each friend pays;
# 3. how many Rs 500 notes are needed and the remaining amount (use // and %);
# 4. the data type of the subtotal and of the grand total, and explain why they differ.

momo = 2
momo_price = 180

thakali = 1
thakali_price = 450

lassi = 3
lassi_price = 120

money = 500

subtotal = 2*momo_price + thakali_price + 3*lassi_price
print("Total price is Rs:", subtotal)

charge = subtotal * 0.1
print("service charge is:", charge)

vat = (subtotal + charge) * 0.13
print(f"total VAT is Rs: {vat: .2f}")

grand_tot = subtotal + charge + vat
print(f"Grand total is Rs: {grand_tot: .2f}")

each_price = grand_tot / 3
print("Each friend total is:", each_price)

needed=int(grand_tot//money)
remaining=(grand_tot%money)

print(f"Rs {money} notes needed: {needed} | remaining Rs {remaining: .2f}")







