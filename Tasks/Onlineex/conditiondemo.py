# 1. Reading 'for...else' as 'for...if_no_break'
nums = [2, 4, 6, 8]
for n in nums:
    if n % 2 != 0:
        print("Found odd:", n)
        break
else:
    print("All even — loop finished without hitting break!")
 
# 2. Never mutate a list while looping over it!
items = [2, 2, 3, 4]
for x in items:
    if x % 2 == 0:
        items.remove(x)
print(items)   # [2, 3] -> SKIPPED the second 2 because indices shifted left!
# Fix: iterate over a copy (items[:]) or build a new list.