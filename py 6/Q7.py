def reverse_rows_inplace(matrix):
    """
    Reverses the rows of a 2D array in-place without using extra memory.
    """
    rows = len(matrix)
    # We only need to iterate through half of the rows to swap them
    for i in range(rows // 2):
        # Swap row i with the corresponding row from the end
        # (rows - 1 - i) calculates the index from the bottom
        matrix[i], matrix[rows - 1 - i] = matrix[rows - 1 - i], matrix[i]

# --- Main Program ---

# 1. Initialize a 2D array (list of lists)
data = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [10, 11, 12]
]

print("Original Array:")
for row in data:
    print(row)

# 2. Apply the in-place reversal
reverse_rows_inplace(data)

print("\nArray after in-place row reversal:")
for row in data:
    print(row)