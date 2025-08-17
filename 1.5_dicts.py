"""
Chapter 1.5 — Collections II: Dictionaries

Concepts:
- Dictionary basics: key-value pairs
- Keys must be hashable (immutable types like str, int, tuple)
- CRUD operations: add, update, delete
- Common methods: get, items, keys, values, pop, popitem, update
- Membership test: in (checks keys only)
- Dictionary comprehensions
- OrderedDict vs dict (insertion order guaranteed in Python 3.7+)

Terminology:
- Hashable: object with stable hash value (used as dict key)
- CRUD: Create, Read, Update, Delete
- View objects: dynamic views returned by dict.keys(), dict.values(), dict.items()
- OrderedDict: from collections, preserves insertion order explicitly
"""

from collections import OrderedDict

print("\n--- Creating Dictionaries ---")
person = {"name": "Alice", "age": 30}
print("Initial dict:", person)

# Add
person["city"] = "Paris"
print("After add:", person)

# Update
person["age"] = 31
print("After update:", person)

# Delete
del person["city"]
print("After delete:", person)

print("\n--- Accessing Elements ---")
print("person['name']:", person["name"])
print("person.get('job', 'N/A'):", person.get("job", "N/A"))

print("\n--- Iterating ---")
for key, value in person.items():
    print(f"{key} -> {value}")

print("\n--- Membership Test ---")
print("Is 'name' a key?", "name" in person)
print("Is 'Alice' a key?", "Alice" in person)

print("\n--- Common Methods ---")
person["country"] = "France"
print("Keys:", list(person.keys()))
print("Values:", list(person.values()))
print("Items:", list(person.items()))
print("Pop key 'age':", person.pop("age"))
print("After pop:", person)
print("Pop last item:", person.popitem())
print("After popitem:", person)

print("\n--- Update ---")
a = {"x": 1, "y": 2}
b = {"y": 3, "z": 4}
a.update(b)
print("After update with b:", a)

print("\n--- Dictionary Comprehension ---")
squares = {x: x**2 for x in range(5)}
print("Squares dict:", squares)

print("\n--- OrderedDict Example ---")

od = OrderedDict()
od["a"] = 1
od["b"] = 2
od["c"] = 3
print("OrderedDict:", od)
