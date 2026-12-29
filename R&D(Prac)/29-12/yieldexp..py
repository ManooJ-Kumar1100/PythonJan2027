#yield is a keyword in Python used inside a function to produce values one at a time.

# - return  → Give the result and exit.
# - yield   → Give the result, pause and continue later.

def get_numbers():
    return 10
    return 20
    return 30 #not used..

result = get_numbers()
print(result)

def get_numbers():
    yield 10
    yield 20
    yield 30

result = get_numbers()
print(result) #print the obj reference...
print(next(result)) #print the first yield value
print(next(result)) #print the second yield value
print(next(result)) #print the third yield value