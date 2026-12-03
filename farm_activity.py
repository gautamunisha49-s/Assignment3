# Q12. Farm activity log(text file)

# 1. Create a file and write initial records
with open("farm_log.txt", "w", encoding="utf-8") as file:
    file.write("2026-11-01,Tomato,Watering,2\n")
    file.write("2026-11-01,Cauliflower,Weeding,3\n")
    file.write("2026-11-02,Tomato,Fertilizer,1\n")
    file.write("2026-11-03,Cauliflower,Harvest,4\n")

# 2. Append a new record
with open("farm_log.txt", "a", encoding="utf-8") as file:
    file.write("2026-11-04,Tomato,Harvest,5\n")

# 3. Read the file and calculate total hours
hours_per_crop = {}
harvest_days = []

with open("farm_log.txt", "r", encoding="utf-8") as file:
    for line in file:
        date, crop, activity, hours = line.strip().split(",")
        hours = int(hours)

        if crop not in hours_per_crop:
            hours_per_crop[crop] = 0

        hours_per_crop[crop] += hours

        if activity == "Harvest":
            harvest_days.append(date + " " + crop)

print("Hours per crop:", hours_per_crop)
print("Harvest days:", harvest_days)

# 4. Count entries using readlines()
with open("farm_log.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()
    print("Entries in log:", len(lines))
