# Q4. A glacial lake is at 17.2 m. In the first hour it rises 0.3 m, and each hour the rise grows by another 0.2
# m (0.3, 0.5, 0.7 ...). The warning level is 20 m and the danger level is 24 m.
# 1. Use a while loop that runs until the level reaches the danger level, printing the level every hour
# (round to 1 decimal).
# 2. Print the warning message only once, the first time the level reaches 20 m (use a True/False
# flag).
# 3. As a safety rule, stop with break after 48 hours.
# 4. Finally print after how many hours the danger level was reached.

level = 17.2        # Starting water level (m)
rise = 0.3          # Initial hourly rise (m)
hours = 0           # Hour counter
warned = False      # Flag to ensure warning prints only once

while level < 24:
    hours += 1
    level += rise

    #  Print every hour rounded to 1 decimal place
    print(f"Hour {hours}: {round(level, 1)} m")

    #  Print warning once when level first reaches 20 m
    if level >= 20 and not warned:
        print("WARNING: level crossed 20.0 m - alert villages")
        warned = True

    #  Safety rule: stop with break after 48 hours
    if hours == 48:
        print("Safety stop triggered after 48 hours.")
        break

    # Increase rise by 0.2 m for the next hour
    rise += 0.2

# 4. Print after how many hours the danger level was reached
if level >= 24:
    print(f"\nDanger level was reached after {hours} hours.")
else:
    print(f"\nDanger level was not reached within {hours} hours.")

