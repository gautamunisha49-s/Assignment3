# Q13. road project progress report (Csv)
import csv

# 1. Create road project data
roads = [
    ["Mid-Hill Link", "Kaski", 42, 120, 96, 85],
    ["Valley Ring Road", "Kathmandu", 27, 300, 210, 60],
    ["Terai Feeder", "Bara", 18, 40, 44, 100],
    ["Mountain Access", "Solukhumbu", 35, 150, 30, 15]
]

# 2. Write data into roads.csv
with open("roads.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "project", "district", "length_km",
        "budget_crore", "spent_crore", "progress"
    ])

    writer.writerows(roads)

# 3. Read CSV file and calculate project reports
reports = []

with open("roads.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        project = row["project"]
        district = row["district"]

        length = float(row["length_km"])
        budget = float(row["budget_crore"])
        spent = float(row["spent_crore"])
        progress = int(row["progress"])

        cost_per_km = budget / length

        if progress == 100:
            status = "Completed"
        elif progress >= 50:
            status = "On track"
        else:
            status = "Delayed"

        over_budget = spent > budget

        if over_budget:
            budget_status = "YES"
        else:
            budget_status = "no"

        print(
            f"{project:18} {cost_per_km:5.2f} crore/km  "
            f"{status:9} over budget: {budget_status}"
        )

        # Store calculated results
        report = {
            "project": project,
            "district": district,
            "cost_per_km": round(cost_per_km, 2),
            "status": status,
            "over_budget": budget_status
        }

        reports.append(report)

# 4. Save results into a new CSV file
with open("roads_report.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = [
        "project", "district", "cost_per_km",
        "status", "over_budget"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(reports)

print(f"Saved roads_report.csv with {len(reports)} projects")
