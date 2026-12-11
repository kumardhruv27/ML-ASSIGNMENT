
import numpy as np

A = np.array([[2, 4], [3, 5], [4, 6]])
B = np.array([[1, 3], [2, 4], [5, 3]])

print("A+B:\n", A+B)
print("A-B:\n", A-B)

print("Element-wise A*B:\n", A*B)

print("A transpose:\n", A.T)

for name, func in [
    ("A@B", lambda: A@B),
    ("det", lambda: np.linalg.det(A)),
    ("inv", lambda: np.linalg.inv(A))
]:
    try:
        print(name, ":", func())
    except Exception:
        print(name, ": not possible")
