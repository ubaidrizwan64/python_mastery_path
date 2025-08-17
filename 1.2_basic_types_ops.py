"""
Chapter 1.2 — Basic Types & Operations

Concepts:
- Core types: int, float, str, bool, NoneType
- Casting & type conversion
- Numeric precision (floats ~15-17 digits)
- Arithmetic operators: +, -, *, /, //, %, **
- String concatenation, repetition, formatting
Terminology:
- Immutable vs Mutable
- Precision limits (float rounding issues)
- Casting
- Floor division vs true division
"""

# Integers (unlimited precision)
x: int = 10**50
print("Big integer:", x)

# Floats (double precision ~15-17 digits)
pi: float = 3.14159
print("Float:", pi)

# Boolean
flag: bool = 10 > 5
print("Flag is:", flag)

# NoneType
nothing = None
print("Nothing:", nothing)

# Casting
print(int("42"), float(5), str(3.14), bool(0))

# Float precision demo
print("0.1 + 0.2 =", 0.1 + 0.2)

# Arithmetic
a, b = 5, 2
print(a + b, a - b, a * b, a / b, a // b, a % b, a**b)

# String concatenation & repetition
s: str = "Py"
print(s + "thon")
print(s * 3)

# String formatting
name, age = "Alice", 30
print(f"My name is {name}, age {age}")  # f-string
print("My name is {}, age {}".format(name, age))  # format
print("My name is %s, age %d" % (name, age))  # old style
