import numpy as np

# Create an array of 10x10 filled with 1s
arr = np.ones((10, 10), dtype=int)

# Use slicing to set the interior (excluding first/last row and column) to 0
# [1:-1, 1:-1] selects from index 1 up to (but not including) the last index
arr[1:-1, 1:-1] = 0

print(arr)