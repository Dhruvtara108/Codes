# Input number of rows
n = int(input("Enter number of rows: "))

# Nested loop for pyramid
for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()   # Move to next line
