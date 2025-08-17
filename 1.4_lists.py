"""
Chapter 1.4 — Collections I: Lists

Concepts:
- Lists: ordered, mutable collections
- Indexing, slicing
- CRUD operations: append, extend, insert, remove, pop
- Iteration & membership tests
- List methods: sort, reverse, count, index
- Copying: shallow vs deep copy
- List comprehensions
- Nested lists

Terminology:
- Mutable: can be changed after creation
- Shallow copy: new object, but inner references are shared
- Deep copy: full independent clone, including nested structures
- Comprehension: concise syntax for building collections
"""

import copy

print("\n--- Creating Lists ---")
lst: list[int] = [1, 2, 3]
print("Initial list:", lst)

print("\n--- Indexing & Slicing ---")
print("First element:", lst[0])
print("Last element:", lst[-1])
print("Slice [0:2]:", lst[0:2])

print("\n--- CRUD Operations ---")
lst.append(4)
print("After append:", lst)
lst.extend([5, 6])
print("After extend:", lst)
lst.insert(1, 99)
print("After insert at index 1:", lst)
lst.remove(99)
print("After remove 99:", lst)
popped = lst.pop()
print("Popped element:", popped, "List now:", lst)

print("\n--- Iteration & Membership ---")
for x in lst:
    print("Item:", x)
print("Is 3 in list?", 3 in lst)

print("\n--- List Methods ---")
nums = [3, 1, 4, 1, 5]
nums.sort()
print("Sorted:", nums)
nums.reverse()
print("Reversed:", nums)
print("Count of 1:", nums.count(1))
print("Index of 4:", nums.index(4))

print("\n--- Shallow vs Deep Copy ---")
nested = [[1, 2], [3, 4]]
shallow = copy.copy(nested)
deep = copy.deepcopy(nested)

shallow[0][0] = 99
print("Original after shallow[0][0]=99:", nested)
deep[0][0] = 42
print("Original after deep[0][0]=42:", nested)

print("\n--- List Comprehensions ---")
squares = [x**2 for x in range(5)]
print("Squares:", squares)

even = [x for x in range(10) if x % 2 == 0]
print("Evens:", even)

print("\n--- Nested Lists ---")
matrix = [[1, 2], [3, 4], [5, 6]]
for row in matrix:
    print("Row:", row)
