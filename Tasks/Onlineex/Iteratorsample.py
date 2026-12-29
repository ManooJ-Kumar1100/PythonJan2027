books = ["Page 1", "Page 2", "Page 3"]   # Iterable (the book)

bookmark = iter(books)                   # Iterator (starts BEFORE Page 1)

print(next(bookmark))   # Gives "Page 1"  (bookmark moves to Page 1)

print(next(bookmark))   # Gives "Page 2"  (bookmark moves to Page 2)

print(next(bookmark))   # Gives "Page 3"  (bookmark moves to Page 3)

print(next(bookmark))   # Nothing left! Raises StopIteration
