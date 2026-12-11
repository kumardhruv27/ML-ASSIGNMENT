
import statistics as st
import numpy as np

m = [45, 50, 55, 60, 60, 65, 70, 75, 80, 90]

print("Mean =", np.mean(m))
print("Median =", np.median(m))

print("Mode =", st.mode(m))
print("Range =", max(m)-min(m))

print("Variance =", np.var(m))
print("Std Dev =", round(np.std(m), 3))
