# Storing employee salaries
salaries = {
    "Manooj": 25000,
    "Arun": 30000,
    "Kumar": 28000
}

# Accessing employee salary
print("Manooj Salary:", salaries.get("Manooj"))

# Adding a new employee
salaries["Vijay"] = 32000

# Updating employee salary
salaries["Arun"] = 35000

# Removing an employee
salaries.pop("Kumar")

# Displaying all employee salaries
print(salaries)

# Calculating total salary
print("Total Salary:", sum(salaries.values()))