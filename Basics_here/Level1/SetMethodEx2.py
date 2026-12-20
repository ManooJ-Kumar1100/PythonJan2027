# Skills known by two employees
employee1 = {"Java", "Python", "SQL", "HTML"}
employee2 = {"Python", "SQL", "React", "CSS"}

# Finding common skills
print("Common Skills:", employee1.intersection(employee2))

# Combining all skills without duplicates
print("All Skills:", employee1.union(employee2))

# Finding skills unique to employee 1
print("Unique Skills:", employee1.difference(employee2))