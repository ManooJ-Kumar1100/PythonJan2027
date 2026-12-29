# ChatGPT Code for Iterator Example
# Creating a list containing 100 books
books = [f"Book {i}" for i in range(1, 101)]

# f"Book {i}" is a formatted string that generates the name of each book in the list.
# The expression inside the curly braces `{i}` is replaced with the current value of
# `i` during each iteration of the list comprehension.

# Converting list into an iterator
book_iterator = iter(books)

#self practice
book_iterator2 = iter(books)

# Printing the first book
print("First Book:", next(book_iterator))

# Moving from 2nd to 50th book
for i in range(2, 50):
    next(book_iterator)

# Printing the 50th book
print("50th Book:", next(book_iterator))

# Printing the next book (51st)
print("Next Book:", next(book_iterator))

#self practice
for i in range(110,100):
    next(book_iterator2)

print("Self Practice Book:", next(book_iterator2))

#Note we cant StopIterator in iterator when its called next(),
#we need to handle try and catch to get manually StopIteration exception
# when we reach the end of the iterator.

# code for that
# # Self Practice
# book_iterator2 = iter(books)
#
# try:
#     for i in range(110):
#         print(next(book_iterator2))
#     print("StopIteration: No more books available!")
#
# except StopIteration:
#     pass