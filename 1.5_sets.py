"""
Chapter 1.5 — Collections II: Sets

Concepts:
- Sets: unordered, mutable collections of unique elements
- Frozenset: immutable version of a set
- CRUD operations: add, remove, discard, pop, clear
- Membership tests: in, not in
- Set operations: union, intersection, difference, symmetric difference
- Subset, superset, disjoint checks
- Set comprehensions
- Common use cases: removing duplicates, fast membership test

Terminology:
- Unordered: no indexing, elements may appear in any order
- Unique: duplicates are automatically removed
- Mutable: set can be modified after creation
- Immutable: frozenset, cannot be modified (hashable, usable as dict key)
- Idempotent operation: adding the same element multiple times doesn’t change the set
"""

import time

print("\n--- Creating Sets ---")
s1: set[int] = {1, 2, 3}
s2: set[int] = set([3, 4, 5])
print("s1:", s1)
print("s2:", s2)

print("\n--- CRUD Operations ---")
s1.add(4)  # add element
print("After add:", s1)
s1.remove(2)  # remove existing element
print("After remove:", s1)
s1.discard(99)  # discard ignores missing element
print("After discard:", s1)
popped = s1.pop()
print("Popped:", popped, "Set now:", s1)
s1.clear()
print("After clear:", s1)

# Reset for next demos
s1, s2 = {1, 2, 3}, {3, 4, 5}

print("\n--- Membership Tests ---")
print("Is 2 in s1?", 2 in s1)
print("Is 9 not in s2?", 9 not in s2)

print("\n--- Set Operations ---")
print("Union (s1 | s2):", s1 | s2)
print("Intersection (s1 & s2):", s1 & s2)
print("Difference (s1 - s2):", s1 - s2)
print("Symmetric difference (s1 ^ s2):", s1 ^ s2)

print("\n--- Subset / Superset / Disjoint ---")
print("s1 subset of s2?", s1.issubset(s2))
print("s1 superset of {1, 2}?", s1.issuperset({1, 2}))
print("s1 disjoint with {9, 10}?", s1.isdisjoint({9, 10}))

print("\n--- Frozenset ---")
fs = frozenset([1, 2, 3])
print("frozenset:", fs)
try:
    fs.add(4)  # ❌ not allowed
except AttributeError as e:
    print("Error (immutable):", e)

print("\n--- Set Comprehensions ---")
squares: set[int] = {x**2 for x in range(6)}
print("Squares:", squares)
evens = {x for x in range(10) if x % 2 == 0}
print("Evens:", evens)

print("\n--- Use Case: Removing Duplicates ---")
nums: list[int] = [1, 2, 2, 3, 3, 4]
unique = set(nums)
print("Original list:", nums)
print("Unique elements:", unique)

print("\n--- Use Case: Fast Membership Test ---")
# Compare list vs set lookup
nums_list = list(range(1000000))
nums_set = set(nums_list)


target = 999999
t0 = time.time()
found = target in nums_list
t1 = time.time()
print("List lookup:", found, "Time:", round(t1 - t0, 6), "s")

t0 = time.time()
found = target in nums_set
t1 = time.time()
print("Set lookup:", found, "Time:", round(t1 - t0, 6), "s")
