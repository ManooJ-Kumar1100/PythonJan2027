
# STRING
# A string stores text inside quotes.

name = "Manooj Kumar"
city = 'Madurai'

print(name)
print(city)
print(type(name))

# 1. BUILT-IN FUNCTIONS

print(len(name))
print(str(100))
print(min("python"))
print(max("python"))
print(sorted("python"))

# 2. CASE METHODS

text = "hello python"

print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.title())
print(text.swapcase())
print(text.casefold())

# 3. SPACE REMOVAL METHODS

text = "   Python Developer   "

print(text.strip())
print(text.lstrip())
print(text.rstrip())

# 4. SEARCH METHODS

text = "Python Developer Python"

print(text.find("Python"))
print(text.rfind("Python"))
print(text.index("Developer"))
print(text.count("Python"))
print(text.startswith("Python"))
print(text.endswith("Python"))

# 5. REPLACE METHOD

text = "I learn Java"

print(text.replace("Java", "Python"))

# 6. SPLIT METHODS

text = "Java,Python,SQL"

print(text.split(","))
print(text.rsplit(","))
print("Hello\nPython".splitlines())

# 7. JOIN METHOD

languages = ["Java", "Python", "SQL"]

print(",".join(languages))

# 8. CHECK METHODS

text = "Python"

print(text.isalpha())
print(text.isdigit())
print(text.isdecimal())
print(text.isnumeric())
print(text.isalnum())
print(text.islower())
print(text.isupper())
print(text.isspace())
print(text.istitle())
print(text.isidentifier())
print(text.isascii())

# 9. ALIGNMENT METHODS

text = "Python"

print(text.center(20, "-"))
print(text.ljust(20, "-"))
print(text.rjust(20, "-"))
print("25".zfill(5))

# 10. INDEXING

text = "Python"

print(text[0])
print(text[1])
print(text[-1])

# 11. SLICING

print(text[0:3])
print(text[2:6])
print(text[::-1])

# 12. STRING OPERATORS

first = "Hello"
second = "Python"

print(first + " " + second)
print(first * 3)
print("Py" in second)
print("Java" not in second)

# 13. FORMATTING

name = "Manooj"
age = 24

print("My name is {} and age is {}".format(name, age))
print(f"My name is {name} and age is {age}")

# 14. OTHER METHODS

text = "Python Developer"

print(text.partition(" "))
print(text.rpartition(" "))
print(text.removeprefix("Python "))
print(text.removesuffix("Developer"))
print(text.encode())

# 15. STRING IMMUTABILITY

text = "Python"

# Strings cannot be changed directly.
# Create a new string instead.

text = text.replace("Python", "Java")

print(text)
