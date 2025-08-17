"""
Chapter 1.4 — Collections I: Tuples

Concepts:
- Tuples: ordered, immutable collections
- Creation: with or without parentheses, single-element needs comma
- Indexing, slicing
- Packing & unpacking
- Immutability vs lists
- Use as dictionary keys (hashable)

Terminology:
- Immutable: cannot change after creation
- Hashable: usable as dict key or set element (if elements inside are immutable)
- Packing: grouping values into a tuple
- Unpacking: assigning tuple values to variables
"""

print("\n--- Creating Tuples ---")
t1 = (1, 2, 3)
t2 = 4, 5, 6
t3 = (42,)  # single element requires comma
print("t1:", t1, "t2:", t2, "t3:", t3)

print("\n--- Indexing & Slicing ---")
print("t1[0]:", t1[0])
print("t1[-1]:", t1[-1])
print("t1[0:2]:", t1[0:2])

print("\n--- Packing & Unpacking ---")
packed = 10, 20, 30
a, b, c = packed
print("Packed:", packed, "Unpacked:", a, b, c)

print("\n--- Immutability ---")
try:
    t1[0] = 99  # ❌ not allowed
except TypeError as e:
    print("Error:", e)

print("\n--- Tuples as Dictionary Keys ---")
coords = {}
coords[(0, 0)] = "Origin"
coords[(1, 2)] = "Point"
print("Dictionary with tuple keys:", coords)
