# Q5. The power of a hydropower plant in kW is P = 1000 × 9.81 × flow × head × efficiency ÷ 1000, where
# flow is in m³/s, head in metres, and efficiency is usually 0.85. Write three functions:
# 1. power_kw(flow, head, efficiency=0.85) - returns the power;
# 2. daily_energy_mwh(power, hours=24) - returns energy in MWh (power × hours ÷ 1000);
# 3. plant_type(power) - returns Micro (below 100 kW), Mini (below 1,000 kW), Small (below
# 10,000 kW) or Large.
# Call them for each plant below, and once more with a different efficiency.


def power_kw(flow, head, efficiency=0.85):
    power = 9.81 * flow * head * efficiency
    return power


def daily_energy_mwh(power, hours=24):
    energy = power * hours / 1000
    return energy


def plant_type(power):
    if power < 100:
        return "Micro"
    elif power < 1000:
        return "Mini"
    elif power < 10000:
        return "Small"
    else:
        return "Large"


plants = [
    ("Upper Valley", 12.0, 140),
    ("Hill Stream", 0.5, 30),
    ("Village Micro", 0.08, 25)
]

for name, flow, head in plants:
    power = power_kw(flow, head)
    energy = daily_energy_mwh(power)
    category = plant_type(power)

    print(f"{name:15} {power:7.1f} kW  {category:6} {energy:.2f} MWh/day")


# Different efficiency: 70%
power = power_kw(0.08, 25, 0.70)

print(f"Village Micro at 70% efficiency: {power:.1f} kW")
