# ALL BASIC TUPLE OPERATIONS IN ONE PROGRAM

# Creating a tuple
t = (10, 20, 30, 40, 50)
print("Original Tuple:", t)

# Accessing elements
print("First element:", t[0])
print("Last element:", t[-1])

# Slicing
print("Slice (1:4):", t[1:4])

# Length of tuple
print("Length of tuple:", len(t))

# Looping through tuple
print("Tuple elements:")
for i in t:
    print(i)

# Checking element exists
if 30 in t:
    print("30 is present in tuple")

# Tuple concatenation
t1 = (1, 2, 3)
t2 = (4, 5, 6)
t3 = t1 + t2
print("Concatenated tuple:", t3)

# Tuple repetition
print("Repeated tuple:", t1 * 3)

# Count and Index
nums = (1, 2, 3, 2, 4, 2)
print("Count of 2:", nums.count(2))
print("Index of 3:", nums.index(3))

# Min, Max, Sum
print("Minimum:", min(nums))
print("Maximum:", max(nums))
print("Sum:", sum(nums))

# Tuple unpacking
a, b, c, d, e = t
print("Unpacked values:", a, b, c, d, e)

# Nested tuple
nested = (1, (2, 3), (4, 5))
print("Nested tuple:", nested)

# Convert list to tuple
lst = [100, 200, 300]
new_tuple = tuple(lst)
print("List to tuple:", new_tuple)

# Tuple immutability
print("Tuples are immutable (cannot change values)")

print("\n--- End of Program ---")
