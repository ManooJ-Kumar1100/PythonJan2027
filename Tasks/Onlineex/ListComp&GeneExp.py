# # List Comprehension — EAGER (builds ALL items right now, uses lots of RAM)
# squares_list = [x * x for x in range(1_000_000)]
#
# # Generator Expression — LAZY (does NOT calculate anything yet, uses ~200 bytes)
# squares_gen = (x * x for x in range(1_000_000))

# List Comprehension (Eager — builds all 1,000,000 items in RAM immediately)
list_comp = [x * x for x in range(1_000_000)]

# Generator Expression (Lazy — builds a tiny recipe object, ~200 bytes!)
gen_expr = (x * x for x in range(200))
# print(list_comp)
for i in range(10):
    print(next(gen_expr))
#print(next(gen_expr))
# print("List size (bytes):", sys.getsizeof(list_comp))  # ~8,448,728 bytes (~8.4 MB)
# print("Gen size  (bytes):", sys.getsizeof(gen_expr))   # ~200 bytes!