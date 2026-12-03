
def bank_deposite():
    amount = float(input("Enter Deposited amount Rs:"))
    interest = float(input("Enter Interest Rate:"))
    time = int(input("Enter time:"))

    simple_interest = amount*time*interest/100
    
    Total_Amount = simple_interest + amount

    print("Simple Interest:", simple_interest)



    print("Total Amount:", Total_Amount)
bank_deposite()

