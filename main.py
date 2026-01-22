# ================================
# BASIC OF PYTHON (BEGINNER)
# ================================

# --------------------------------
# 1. Output in Python
# --------------------------------
print("Hello")
print("World\n")

# --------------------------------
# 2. Variables
# --------------------------------
age = 18            # integer
price = 99.99       # float
name = "Jayesh"     # string
is_online = True    # boolean
nothing = None      # null-like value

print("Name:", name)
print("Age:", age)
print("Price:", price)
print("Is Online:", is_online)
print("Nothing:", nothing, "\n")

# --------------------------------
# 3. Data Types Check
# --------------------------------
print("Data Types:")
print(type(name))
print(type(age))
print(type(price))
print(type(is_online))
print(type(nothing), "\n")

# --------------------------------
# 4. Lists (Array in Python)
# --------------------------------
skills = ["Python", "JavaScript", "C++"]
print("Skills List:", skills)
print("First Skill:", skills[0], "\n")

# --------------------------------
# 5. Tuples (Immutable List)
# --------------------------------
colors = ("Red", "Green", "Blue")
print("Colors Tuple:", colors, "\n")

# --------------------------------
# 6. Dictionaries (Object / Map)
# --------------------------------
student = {
    "name": "Jayesh",
    "age": 18,
    "course": "Python"
}
print("Student Dictionary:", student)
print("Student Name:", student["name"], "\n")

# --------------------------------
# 7. Basic Operators
# --------------------------------
a = 10
b = 3

print("Operators:")
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a % b =", a % b)
print("a ** b =", a ** b, "\n")

# --------------------------------
# 8. Conditional Statement
# --------------------------------
num = 5
if num > 0:
    print(num, "is Positive")
elif num == 0:
    print("Zero")
else:
    print(num, "is Negative")

# --------------------------------
# 9. Functions
# --------------------------------
def add(x, y):
    return x + y

print("\nFunction Example:")
print("10 + 20 =", add(10, 20))

# --------------------------------
# END
# --------------------------------
print("\n--- End of Python Basics ---")
