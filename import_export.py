# Q8. Import and export summary

trade = [
    ("Carpet", "USA", "export", 12.5),
    ("Petroleum", "India", "import", 210.0),
    ("Tea", "India", "export", 8.2),
    ("Pashmina", "UK", "export", 6.1),
    ("Vehicles", "Japan", "import", 45.3),
    ("Cardamom", "India", "export", 9.7)
]


# 1. Calculate total exports and imports

total_exports = 0
total_imports = 0

for product, country, kind, value in trade:

    if kind == "export":
        total_exports += value

    elif kind == "import":
        total_imports += value


balance = total_exports - total_imports

print(f"Exports: {total_exports} M USD, Imports: {total_imports} M USD")
print(f"Trade balance: {balance} M USD")


# 2. Find top export product

exports = []

for product, country, kind, value in trade:

    if kind == "export":
        exports.append((product, value))

top_export = max(exports, key=lambda x: x[1])

print(f"Top export: {top_export[0]} {top_export[1]}")


# 3. Collect trading partners using set

partners = set()

for product, country, kind, value in trade:
    partners.add(country)

print("Trading partners:", sorted(partners))


# 4. First record and product

print(f"First record: {trade[0]} -> product: {trade[0][0]}")


# Count deals with India

india_deals = 0

for product, country, kind, value in trade:

    if country == "India":
        india_deals += 1

print("Deals with India:", india_deals)


# 5. Tuple immutability

# trade[0][3] = 15
# This gives TypeError because tuples are immutable.
