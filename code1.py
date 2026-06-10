import numpy as np

# Define matrix A
A = np.array([
    [1, 2, 3],
    [0, 1, 4],
    [5, 6, 0]
])

# Calculate the inverse matrix
A_inv = np.linalg.inv(A)
print("Inverse Matrix (A^-1):\n", A_inv)
print("\n" + "-"*40 + "\n")

# Check verification products
prod1 = np.dot(A, A_inv)
prod2 = np.dot(A_inv, A)

print("Verification AA^-1:\n", prod1)
print("\nVerification A^-1A:\n", prod2)