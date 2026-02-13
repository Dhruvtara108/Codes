import numpy as np

# 1. Create an 8x8 array filled with zeros
checkerboard = np.zeros((8, 8), dtype=int)

# 2. Use slicing to set alternating elements to 1
# Fill 1s on even rows, odd columns
checkerboard[::2, 1::2] = 1

# Fill 1s on odd rows, even columns
checkerboard[1::2, ::2] = 1

print("8x8 Checkerboard Pattern:")
print(checkerboard)