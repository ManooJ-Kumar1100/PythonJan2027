# Creating a set with duplicate values
numbers = {10, 20, 30, 20, 40, 10}

# Duplicate values are automatically removed
print(numbers)

# Adding an element
numbers.add(50)

# Removing an element
numbers.discard(20)

# Checking an element
print(30 in numbers)

# Counting unique elements
print(len(numbers))