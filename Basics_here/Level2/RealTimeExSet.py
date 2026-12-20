# Total registered employee IDs
employees = {101, 102, 103, 104, 105}

# Employee IDs recorded in attendance
# Duplicate ID 102 may occur due to repeated check-in
attendance = {101, 102, 102, 104}

# Set automatically removes duplicate employee IDs
print("Present Employees:", attendance)

# Finding employees who attended work
present = employees.intersection(attendance)
print("Present IDs:", present)

# Finding employees who did not attend
absent = employees.difference(attendance)
print("Absent IDs:", absent)

# Counting employees present
print("Present Count:", len(present))

# Counting employees absent
print("Absent Count:", len(absent))
