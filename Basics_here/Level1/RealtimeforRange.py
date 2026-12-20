# Generate employee IDs from 1001 to 1005
employee_ids = range(1001, 1006)

# Display all generated employee IDs
for emp_id in employee_ids:
    print("Employee ID:", emp_id)

# Count the generated employee IDs
print("Total Employees:", len(employee_ids))

# Check whether employee ID 1003 exists
print("Employee ID 1003 Exists:", 1003 in employee_ids)
