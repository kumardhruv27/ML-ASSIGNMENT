
import numpy as np

np.random.seed(42)

a = np.random.randint(1, 101, 20)

print("Array:", a)

print("Max:", a.max(), "Min:", a.min())

print("Mean:", a.mean(), "Median:", np.median(a))

print("Sorted:", np.sort(a))

print("Even:", a[a % 2 == 0])

M = a.reshape(4, 5)
print(M)

print("Row sum:", M.sum(axis=1))

print("Column sum:", M.sum(axis=0))
