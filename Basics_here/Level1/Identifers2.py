
# Identifiers are names given to variables, functions and classes.

# Valid identifiers
name = "Manooj"
age = 24
employee_id = 101
_salary = 25000
name1 = "Python"

print(name)
print(age)
print(employee_id)
print(_salary)
print(name1)

# Case sensitivity
Name = "Kumar"
NAME = "Developer"

print(name)
print(Name)
print(NAME)

# Function identifier
def calculate_salary():
    salary = 25000
    return salary

print(calculate_salary())

# Class identifier
class Employee:
    pass

employee = Employee()
print(type(employee))

# Check identifiers
print("employee_name".isidentifier())
print("123employee".isidentifier())
print("employee-name".isidentifier())
print("class".isidentifier())

# Naming conventions
first_name = "Manooj"       # snake_case
MAX_LIMIT = 100             # UPPER_CASE
