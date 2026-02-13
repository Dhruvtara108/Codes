def flatten_with_loops(matrix):
    """Flattens a 2D array using nested for-loops."""
    flattened = []
    for row in matrix:
        for element in row:
            flattened.append(element)
    return flattened

def flatten_with_comprehension(matrix):
    """Flattens a 2D array using a single-line list comprehension."""
    return [element for row in matrix for element in row]

# --- Main Program ---

# 1. Define a 2D array (list of lists)
matrix_2d = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
]

print("Original 2D Array:")
for row in matrix_2d:
    print(row)

# 2. Call the functions
result_loops = flatten_with_loops(matrix_2d)
result_comp = flatten_with_comprehension(matrix_2d)

# 3. Print the results
print("\nFlattened Array (using loops):")
print(result_loops)

print("\nFlattened Array (using list comprehension):")
print(result_comp)

# Verify if both outputs are identical
print(f"\nResults match: {result_loops == result_comp}")