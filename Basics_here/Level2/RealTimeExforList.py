
# HRMS PROJECT - EMPLOYEE MANAGEMENT USING LIST

# Creating a list to store employee names
employees = ["Manooj", "Arun", "Kumar", "Rahul"]

# append() - Adding a newly joined employee
employees.append("Vijay")

# remove() - Removing an employee who resigned
employees.remove("Rahul")

# Displaying all employee names
print("Employee List:", employees)

# len() - Finding the total number of employees
print("Total Employees:", len(employees))

# in - Checking whether an employee exists
print("Manooj Exists:", "Manooj" in employees)

# sort() - Arranging employee names alphabetically
employees.sort()
print("Sorted Employee List:", employees)

# Accessing the first employee in the list
print("First Employee:", employees[0])

# Accessing the last employee in the list
print("Last Employee:", employees[-1])
