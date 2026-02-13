# Assign different types of values
name = "Dhruv Mishra"      # string
age = 20                   # integer
height = 5.9               # float
is_student = True          # boolean
skills = ["Python", "C++", "AI"]   # list
details = {"city": "Jamshedpur", "year": 2025}  # dictionary

# Print all variables
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)
print("Skills:", skills)
print("Details:", details)

# Display types of each variable
print("\nTypes of variables:")
print("Type of name:", type(name))
print("Type of age:", type(age))
print("Type of height:", type(height))
print("Type of is_student:", type(is_student))
print("Type of skills:", type(skills))
print("Type of details:", type(details))

# Delete a particular variable
del height
print("\nDeleted variable: height")

# Assign two integer variables
a = 15
b = 20

# Print and compare
print("\nValue of a:", a)
print("Value of b:", b)

if a > b:
    print("a is greater than b")
elif a < b:
    print("a is smaller than b")
else:
    print("a is equal to b")
