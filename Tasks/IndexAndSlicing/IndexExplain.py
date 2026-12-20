# Indexing - Accessing individual elements using position.

# Positive indexing starts from 0
# Negative indexing starts from -1

# Example:
# P  Y  T  H  O  N
# 0  1  2  3  4  5
# -6 -5 -4 -3 -2 -1

# Syntax:
# variable[index]


#STRING EXAMPLE
language = "PYTHON"

# Accessing characters using positive indexing
print(language[0])   # P
print(language[2])   # T

# Accessing characters using negative indexing
print(language[-1])  # N
print(language[-2])  # O

# List EXAMPLE
employees = ["Manooj", "Arun", "Kumar", "Rahul"]

# Accessing employee names
print(employees[0])   # Manooj
print(employees[2])   # Kumar

# Accessing from the end
print(employees[-1])  # Rahul
print(employees[-2])  # Kumar

# Updating an employee name
employees[1] = "Vijay"

print(employees)