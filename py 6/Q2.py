import numpy as np

# Create 10x5 array with random numbers between 1 and 100
arr = np.random.randint(1, 101, size=(10, 5))
print("Original Array:\n", arr)
print("-" * 30)

# i) Sum of odd numbers
print("i) Sum of odd numbers:", np.sum(arr[arr % 2 != 0]))

# ii) Sum of even numbers
print("ii) Sum of even numbers:", np.sum(arr[arr % 2 == 0]))

# iii) Sum of diagonal elements
# Note: Since it's 10x5, np.trace() or .diagonal() takes elements where i == j
print("iii) Sum of diagonal elements:", np.trace(arr))

# iv) Transpose of the array
print("iv) Transpose of the array:\n", arr.T)

# v) 2nd, 3rd, 4th, 5th and 6th row (Indices 1 to 5)
sub_matrix = arr[1:6, :]
print("v) 2nd through 6th rows:\n", sub_matrix)

# vi) Multiply those rows by -1 and print updated array
arr[1:6, :] = arr[1:6, :] * -1
print("vi) Updated array (Rows 2-6 multiplied by -1):\n", arr)

# vii) Flatten the sub-matrix (2nd to 6th rows)
# We use the updated values from step vi
print("vii) Flattened sub-matrix:\n", arr[1:6, :].flatten())

# viii) Sum of all elements
print("viii) Sum of all elements:", np.sum(arr))

# ix) Mean of all elements
print("ix) Mean of all elements:", np.mean(arr))

# x) Median of all elements
print("x) Median of all elements:", np.median(arr))

# xi) Standard Deviation
print("xi) Standard Deviation:", np.std(arr))

# xii) Flatten entire array and sort in increasing order
sorted_flat = np.sort(arr.flatten())
print("xii) Flattened and sorted array:\n", sorted_flat)