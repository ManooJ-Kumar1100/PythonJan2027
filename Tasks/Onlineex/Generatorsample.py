def make_numbers():
    print("  [Step A] Function woke up! Preparing 1...")
    yield 1

    print("  [Step B] Function resumed! Preparing 2...")
    yield 2

    print("  [Step C] Function resumed! Preparing 3...")
    yield 3

    print("  [Step D] No more yields left!")

# 1. Calling the function does NOT run a single line inside it!
gen = make_numbers()
print("Generator created:", gen)

# 2. First next() -> runs until the FIRST yield, then FREEZES
print("Got:", next(gen))

# 3. Second next() -> wakes up AFTER yield 1, runs until yield 2, then FREEZES
print("Got:", next(gen))

# 4. Third next() -> wakes up AFTER yield 2, runs until yield 3, then FREEZES
print("Got:", next(gen))