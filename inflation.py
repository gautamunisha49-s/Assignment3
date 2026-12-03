# Q6. 1. Write future_price(price, rate, years) that uses a loop to apply inflation every year.
# Find the price of a Rs 150 momo plate after 5 years at 6.5% inflation.
# 2. Write a recursive version future_price_rec(price, rate, years) and show it gives
# the same answer. (Base case: years == 0.)
# 3. Write growth_rate(old, new) that returns the percentage change, and use it on the data
# below. Real growth = GDP growth − inflation.


# 1. Using loop to calculate future price

def future_price(price, rate, years):
    for i in range(years):
        price = price + (price * rate / 100)

    return price


price = future_price(150, 6.5, 5)

print(f"Momo plate Rs 150 after 5 years at 6.5%: {price:.2f}")


# 2. Using recursion to calculate future price

def future_price_rec(price, rate, years):
    if years == 0:
        return price

    new_price = price + (price * rate / 100)

    return future_price_rec(new_price, rate, years - 1)


result = future_price_rec(150, 6.5, 5)

print(f"Same answer with recursion: {result:.2f}")


# 3. Function to calculate growth rate

def growth_rate(old, new):
    growth = ((new - old) / old) * 100
    return growth


# Given GDP and inflation data

gdp = {
    2021: 36.9,
    2022: 39.5,
    2023: 40.8,
    2024: 42.9
}

inflation = {
    2022: 7.7,
    2023: 5.4,
    2024: 4.1
}


# Calculate GDP growth and real growth

for year in inflation:
    old_gdp = gdp[year - 1]
    new_gdp = gdp[year]

    growth = growth_rate(old_gdp, new_gdp)

    real_growth = growth - inflation[year]

    print(
        f"{year}: GDP growth {growth:.2f}%, "
        f"inflation {inflation[year]}%, "
        f"real growth {real_growth:.2f}%"
    )
