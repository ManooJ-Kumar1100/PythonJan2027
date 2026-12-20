# Storing one employee's complete details
employee = {
    "employee_id": 101,
    "name": "Manooj",
    "department": "Java Development",
    "designation": "Software Developer",
    "salary": 35000
}

# Accessing employee information using keys
print("Employee ID:", employee["employee_id"])
print("Employee Name:", employee["name"])
print("Department:", employee["department"])

# Adding a new employee detail
employee["email"] = "manooj@example.com"

# Updating employee salary
employee["salary"] = 40000

# Displaying all employee details
print("Updated Employee Record:", employee)

# Checking whether an employee has an email
print("Email Available:", "email" in employee)

# Displaying all employee fields
print("Employee Details:", employee.items())
