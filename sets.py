# Creation of first set
s1: set[int] = {1, 2, 3}
s1.add(4)  # Adding an element: {1, 2, 3, 4}
s1.remove(2)  # Removing an element: {1, 3, 4}
s1.discard(5)  # Remove Safely (no error if missing): {1, 3, 4}

# Creation of second set
s2: set[int] = set([3, 4, 5])

# Union: {1, 3, 4, 5}
s3: set[int] = s1.union(s2)
s4: set[int] = s1 | s2

# Intersection: {3}
s5: set[int] = s1.intersection(s2)
s6: set[int] = s1 & s2

# Difference: {1}
s7: set[int] = s1.difference(s2)
s8: set[int] = s1 - s2

# Symmetric Difference: {1, 2, 4, 5}
s9: set[int] = s1.symmetric_difference(s2)
s10: set[int] = s1 ^ s2

# This script demonstrates the creation and manipulation of sets in Python,
# Displaying the created sets
print("--- Created Sets ---")
print(f"s1 - created Set 1: {s1}")
print(f"s2 - created Set 2: {s2}")

# Displaying the results of set operations
print("\n--- Set Operations ---")
print(f"s3 - (union of s1 and s2): {s3}")
print(f"s4 - (union of s1 and s2): {s4}")
print(f"s5 - (intersection of s1 and s2): {s5}")
print(f"s6 - (intersection of s1 and s2): {s6}")
print(f"s7 - (difference of s1 and s2): {s7}")
print(f"s8 - (difference of s1 and s2): {s8}")
print(f"s9 - (symmetric difference of s1 and s2): {s9}")
print(f"s10 - (symmetric difference of s1 and s2): {s10}")

# Displaying the results of set operations tests
print("\n--- Set Operations Tests ---")
# Equality check: if both sets have the same elements
print(f"Test - if s1 is equal to s2: {s1 == s2}")
# Subset check: if s1 is entirely contained within s3
print(f"Test - if s1 is a subset of s3: {s1.issubset(s3)}")
# Superset check: if s3 contains all elements of s2
print(f"Test - if s3 is a superset of s2: {s3.issuperset(s2)}")
# Disjoint check: if no common elements
print(f"Test - if s1 is disjoint with s2: {s1.isdisjoint(s2)}")
# Membership Check: if checking if 2 is an element of s1
print(f"Test - if s1 contains 2: {2 in s1}")


# Set Comprehensions
print("\n--- Set Comprehensions ---")
# Creating a set of squares
squares: set[int] = {x**2 for x in range(5)}  # {0, 1, 4, 9, 16}
print(f"Set of Squares: {squares}")


# use case
print("\n--- Use Case: Removing Duplicates ---")
# Removing duplicates from a list
nums: list[int] = [1, 2, 3, 3, 4]
unique: set[int] = set(nums)  # {1,2,3,4}
print(f"List {nums} contains unique Elements: {unique}")
