# Q9. Tourist destinations

group_a = {"Kathmandu", "Pokhara", "Chitwan", "Lumbini"}
group_b = {"Kathmandu", "Pokhara", "Everest Base Camp", "Bandipur"}
group_c = {"Pokhara", "Rara Lake", "Lumbini"}

# 1. Places visited by A or B

a_or_b = group_a | group_b
print("A or B:", ", ".join(sorted(a_or_b)))

# 2. Places visited by both A and B

both = group_a & group_b
print("Both A and B:", ", ".join(sorted(both)))

# 3. Places visited only by A

only_a = group_a - group_b
print("Only A:", ", ".join(sorted(only_a)))


# 4. Places visited by A or B but not both
different = group_a ^ group_b
print("A or B, not both:", ", ".join(sorted(different)))


# 5. Places visited by all three groups
all_three = group_a & group_b & group_c
print("All three groups:", ", ".join(sorted(all_three)))

# 6. Add Bandipur to group C
group_c.add("Bandipur")

# Check membership
print("Has group C visited Bandipur?", "Bandipur" in group_c)

# 7. Count unique places
unique_places = group_a | group_b | group_c
print("Unique places:", len(unique_places))
