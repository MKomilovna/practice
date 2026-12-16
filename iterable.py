print("=== Iterable objects & RANGE ====")
# Iterable objets > string dict tuple list range map filter

range_obj = range(3)
print("range_obj:", range_obj)

for letter in "MIT":
    print(f"the letter: {letter}")
for ele in range_obj:
    print(f"the element: {ele}")
