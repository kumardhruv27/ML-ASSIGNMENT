
import numpy as np

X = np.array([2, 4, 6])
Y = np.array([1, 3, 5])

print("X+Y =", X+Y)

print("Dot =", np.dot(X, Y))

print("|X| =", round(np.linalg.norm(X), 3))

print("Distance =", round(np.linalg.norm(X-Y), 3))
