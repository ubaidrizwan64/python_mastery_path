"""
Chapter 1.3 — Strings & Text

Concepts:
- String basics: sequence, indexing, slicing
- Immutability (cannot modify in-place)
- Common string methods: lower, upper, strip, replace, find, count
- Splitting & joining
- String formatting: f-strings, format(), old-style %
- Encoding & decoding (Unicode → bytes)
- Regular expressions (regex) basics

Terminology:
- Sequence: ordered collection supporting indexing/slicing
- Immutable: object that cannot be modified after creation
- Encoding: converting str → bytes
- Decoding: converting bytes → str
- Regex: pattern language for searching/matching text
"""

import re

print("\n--- Indexing & Slicing ---")
s: str = "Python"
print("First char:", s[0])
print("Last char:", s[-1])
print("Slice [1:4]:", s[1:4])
print("Reversed:", s[::-1])

print("\n--- Immutability ---")
try:
    s[0] = "J"  # ❌ not allowed
except TypeError as e:
    print("Error:", e)

print("\n--- Common Methods ---")
print("' hello '.strip():", " hello ".strip())
print("'hello'.replace('h','y'):", "hello".replace("h", "y"))
print("'Hello'.lower():", "Hello".lower())
print("'world'.upper():", "world".upper())
print("'banana'.count('a'):", "banana".count("a"))
print("'banana'.find('na'):", "banana".find("na"))

print("\n--- Splitting & Joining ---")
words = "one,two,three".split(",")
print("Split:", words)
print("Join with -:", "-".join(words))

print("\n--- Formatting ---")
name, age = "Alice", 30
print(f"f-string: {name} is {age}")
print("format(): {} is {}".format(name, age))
print("old-style: %s is %d" % (name, age))

print("\n--- Encoding & Decoding ---")
text = "Python"
encoded = text.encode("utf-8")
print("Encoded:", encoded)
decoded = encoded.decode("utf-8")
print("Decoded:", decoded)

print("\n--- Regex Basics ---")
sample = "Order IDs: A123, B456, C789"
print("Find all digits:", re.findall(r"\d+", sample))
print("Find all ID patterns:", re.findall(r"[A-Z]\d+", sample))
print("Match start (Order):", re.match(r"Order", sample) is not None)
print("Search anywhere (C789):", re.search(r"C789", sample) is not None)
