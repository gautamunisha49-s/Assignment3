# Ask for an amount in US dollars. Using 1 USD = 133.5 NPR and 1 INR = 1.6 NPR (sample rates), 
# print the amount in Nepali rupees and in Indian rupees (2 decimals).

amount = float(input("Enter amount in us doller:"))
nepali_rs = amount * 133.5
print(f"Total nepali rupees: {nepali_rs: .2f}" )

indian_rs = nepali_rs / 1.6
print(f"Indian rupees is: {indian_rs: .2f}")