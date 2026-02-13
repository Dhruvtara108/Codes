import numpy as np

class ArrayManager:
    def __init__(self, data):
        self.matrix = np.array(data)

    def reverse_elements_in_rows(self):
        # a. Reverse order of elements in each row (flip horizontally)
        return self.matrix[:, ::-1]

    def reverse_rows(self):
        # b. Reverse order of the rows (flip vertically)
        return self.matrix[::-1, :]

    def reverse_both(self):
        # c. Reverse both columns and rows
        return self.matrix[::-1, ::-1]

    def cut_boundaries(self):
        # d. Cut first/last row and first/last column
        # Using slicing [start:stop] where stop is exclusive
        return self.matrix[1:-1, 1:-1]

    def __str__(self):
        return str(self.matrix)

# Example usage:
data = [
    [11, 12, 13, 14, 15],
    [21, 22, 23, 24, 25],
    [31, 32, 33, 34, 35],
    [41, 42, 43, 44, 45]
]

manager = ArrayManager(data)

print("Original Array:")
print(manager)

print("\na. Elements of each row reversed:")
print(manager.reverse_elements_in_rows())

print("\nb. Rows in reverse order:")
print(manager.reverse_rows())

print("\nc. Both rows and columns reversed:")
print(manager.reverse_both())

print("\nd. Boundaries cut (first/last row & column removed):")
print(manager.cut_boundaries())