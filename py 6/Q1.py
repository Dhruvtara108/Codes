import time
import numpy as np

size = 100

A = [[i + j for j in range(size)] for i in range(size)]
B = [[i * j for j in range(size)] for i in range(size)]

start_list = time.time()
result_list = [[0 for _ in range(size)] for _ in range(size)]
for i in range(size):
    for j in range(size):
        for k in range(size):
            result_list[i][j] += A[i][k] * B[k][j]
end_list = time.time()

list_duration = end_list - start_list

A_np = np.array(A)
B_np = np.array(B)

start_np = time.time()
result_np = np.dot(A_np, B_np)
end_np = time.time()

np_duration = end_np - start_np

print(f"Python Lists Time: {list_duration:.6f} seconds")
print(f"NumPy Array Time:  {np_duration:.6f} seconds")
print(f"Speedup: {list_duration / np_duration:.2f}x")