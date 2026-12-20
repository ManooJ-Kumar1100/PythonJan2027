# Creating a student dictionary
student = {
    "name": "Manooj",
    "age": 24,
    "course": "Python"
}

# Accessing values
print(student["name"])

# Adding a new key-value pair
student["city"] = "Madurai"

# Updating an existing value
student["age"] = 25

# Getting all keys
print(student.keys())

# Getting all values
print(student.values())

# Getting all key-value pairs
print(student.items())

# Checking whether a key exists
print("course" in student)