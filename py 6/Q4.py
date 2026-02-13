import numpy as np

def solve_inverse_method(A_list, B_list, system_name):
    A = np.array(A_list)
    B = np.array(B_list)
    
    print(f"--- {system_name} ---")
    # Step 1: Check the determinant
    det = np.linalg.det(A)
    if np.isclose(det, 0):
        print("The determinant is 0. The matrix is singular and cannot be inverted.")
        print("The inverse matrix method cannot be applied to this system.")
    else:
        # Step 2: Compute the inverse and multiply by B
        A_inv = np.linalg.inv(A)
        X = np.dot(A_inv, B)
        print(f"Solution: x = {X[0]:.2f}, y = {X[1]:.2f}" + (f", z = {X[2]:.2f}" if len(X) > 2 else ""))
    print()

# i) x + 2y = -4, 2x + 4y = -8
solve_inverse_method([[1, 2], [2, 4]], [-4, -8], "System (i)")

# ii) x + 2y + 3z = 6, 2x - 3y + 2z = 14, 3x + y - z = -2
solve_inverse_method([[1, 2, 3], [2, -3, 2], [3, 1, -1]], [6, 14, -2], "System (ii)")