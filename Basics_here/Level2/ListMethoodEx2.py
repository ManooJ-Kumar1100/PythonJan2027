marks = [80, 65, 90, 75, 85]

print("Total:", sum(marks))
print("Highest:", max(marks))
print("Lowest:", min(marks))

marks.sort()

print("Sorted:", marks)
print("Top 3:", marks[-3:])