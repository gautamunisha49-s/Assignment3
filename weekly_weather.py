# Q7


# Given data

temps = [18.5, 21.0, 22.4, 19.8, 24.1, 25.3, 20.2]

rain = [0, 12.5, 70.2, 118.0, 3.4, 0, 66.0]


# 1. Average temperature and hottest temperature

average = sum(temps) / len(temps)

hottest = max(temps)

day = temps.index(hottest) + 1

print(f"Average temperature: {average:.2f} C")
print(f"Hottest: {hottest} C on day {day}")


# 2. Sorted temperatures and last 3 days

sorted_temps = sorted(temps)

print("Sorted:", sorted_temps)

print("Last 3 days:", temps[-3:])


# 3. Days above average temperature

above_average = [
    i + 1 for i in range(len(temps))
    if temps[i] > average
]

print("Days above average:", above_average)


# Days with heavy rainfall

heavy_rain = [
    i + 1 for i in range(len(rain))
    if rain[i] >= 64.5
]

print("Heavy rain days (>= 64.5 mm):", heavy_rain)


# 4. Count dry days and total rainfall

dry_days = rain.count(0)

total_rain = sum(rain)

print(f"Dry days: {dry_days} | total rain: {total_rain} mm")


# 5. Add day 8

temps.append(23.0)

rain.append(80.5)

print(
    f"After adding day 8: {len(temps)} days, "
    f"wettest: {max(rain):.1f} mm"
)
