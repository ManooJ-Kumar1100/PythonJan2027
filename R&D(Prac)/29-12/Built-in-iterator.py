# ChatGPT for Reference
# =====================================================
# PYTHON - ITERATOR RELATED BUILT-IN FUNCTIONS
# =====================================================


# 1. iter() and next()
# iter() converts an iterable into an iterator.
# next() fetches the next element from the iterator.

print("\n1. ITER() AND NEXT()")

books = ["Java", "Python", "SQL", "Spring Boot"]

book_iterator = iter(books)

print(next(book_iterator))  # Java
print(next(book_iterator))  # Python
print(next(book_iterator))  # SQL


# 2. enumerate()
# enumerate() provides both index and value.
# Useful for employee numbering in HRMS.

print("\n2. ENUMERATE()")

employees = ["Manooj", "Arun", "Kumar", "Vijay"]

for index, employee in enumerate(employees, start=1):
    print(index, employee)


# 3. zip()
# zip() combines two or more iterables.
# Useful for combining employee names and salaries.

print("\n3. ZIP()")

names = ["Manooj", "Arun", "Kumar"]
salaries = [30000, 35000, 40000]

for name, salary in zip(names, salaries):
    print(name, "-", salary)


# 4. map()
# map() applies a function to every element.
# Returns an iterator.
# Here we increase every employee's salary by 10%.

print("\n4. MAP()")

salaries = [30000, 35000, 40000]

updated_salaries = map(lambda salary: salary * 1.10, salaries)

print(list(updated_salaries))


# 5. filter()
# filter() selects elements based on a condition.
# Returns an iterator.
# Here we find employees earning above 35000.

print("\n5. FILTER()")

salaries = [30000, 35000, 40000, 45000]

high_salaries = filter(lambda salary: salary > 35000, salaries)

print(list(high_salaries))


# 6. sorted()
# sorted() arranges elements in ascending order.
# Returns a new sorted list, not an iterator.

print("\n6. SORTED()")

marks = [85, 60, 95, 70, 75]

sorted_marks = sorted(marks)

print(sorted_marks)


# 7. reversed()
# reversed() returns an iterator in reverse order.
# Useful for displaying the latest bookings first.

print("\n7. REVERSED()")

bookings = ["Booking 1", "Booking 2", "Booking 3"]

for booking in reversed(bookings):
    print(booking)


# 8. StopIteration
# StopIteration occurs when an iterator has no more elements.
# We can handle it using try-except.

print("\n8. STOPITERATION")

numbers = [10, 20, 30]

number_iterator = iter(numbers)

try:
    while True:
        print(next(number_iterator))

except StopIteration:
    print("No more elements available!")


# =====================================================
# END OF ITERATOR BUILT-IN FUNCTIONS
# =====================================================