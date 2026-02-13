# Input coordinates
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

# Calculate distance using operators only
distance = ((x2 - x1)**2 + (y2 - y1)**2)**0.5

# Display result
print("Distance between the points =", distance)
