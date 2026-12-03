# Q14. District risk Dashboard(JSON + exceptions)

import json

# 1. District data
districts = [
    {"name": "Sunsari", "rain_mm": 145, "temp_c": 31, "humidity": 85},
    {"name": "Dang", "rain_mm": 10, "temp_c": 36, "humidity": 22},
    {"name": "Kaski", "rain_mm": "NA", "temp_c": 24, "humidity": 70},
    {"name": "Jumla", "rain_mm": 5, "temp_c": 12},
    {"name": "Chitwan", "rain_mm": 70, "temp_c": 33, "humidity": 28}
]

# 2. Save data into JSON file
with open("districts.json", "w", encoding="utf-8") as file:
    json.dump(districts, file, indent=4)

# 3. Read JSON file with exception handling
try:
    with open("districts.json", "r", encoding="utf-8") as file:
        data = json.load(file)

except FileNotFoundError:
    print("Error: districts.json file not found")
    data = []

except json.JSONDecodeError:
    print("Error: Invalid JSON file")
    data = []

# 4. Calculate flood and fire risk
summary = []

for district in data:
    name = district.get("name", "Unknown")

    try:
        rain = float(district["rain_mm"])
        temp = float(district["temp_c"])
        humidity = float(district["humidity"])

    except ValueError:
        print(f"Skipped {name}: rain value {district['rain_mm']!r} is not a number")
        continue

    except KeyError as error:
        print(f"Skipped {name}: missing {error}")
        continue

    # Flood risk
    if rain >= 100:
        flood_risk = "High"
    elif rain >= 50:
        flood_risk = "Medium"
    else:
        flood_risk = "Low"

    # Fire risk
    if temp > 30 and humidity < 30:
        fire_risk = "High"
    else:
        fire_risk = "Low"

    result = {
        "district": name,
        "flood_risk": flood_risk,
        "fire_risk": fire_risk
    }

    summary.append(result)

# 5. Save risk summary into another JSON file
with open("risk_summary.json", "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=4)

# 6. Display results
for item in summary:
    print(item)

print(f"Saved {len(summary)} districts to risk_summary.json")
