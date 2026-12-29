#An Iterator is an object that allows us to access elements one at a time and remembers where we stopped.

#Two inbuilt funvtion in python
#iter()
#next()
#in java hasNext()...
#Basic code
employees = ["Manooj", "Arun", "Kumar", "Vijay"]

# Creating an iterator
emp_iterator = iter(employees)

# Fetching elements one by one
print(next(emp_iterator))
print(next(emp_iterator))
print(next(emp_iterator))
print(next(emp_iterator))
#print(next(emp_iterator))  # This will raise StopIteration as there are no more elements