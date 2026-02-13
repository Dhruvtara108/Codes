# Initialize a set
my_set = {10, 20, 30, 40, 50}

# Input the element to search
x = int(input("Enter an element to check: "))

# Check using operator only
if x in my_set:
    print(x, "is present in the set.")
else:
    print(x, "is NOT present in the set.")
