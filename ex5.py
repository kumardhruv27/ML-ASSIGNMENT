
import numpy as np

r, b, g = 5, 3, 2
n = r+b+g

print("P(Red) =", r/n)
print("P(Blue) =", b/n)
print("P(Green) =", g/n)

print("P(Red or Blue) =", (r+b)/n)

print("P(Not Green) =", 1-g/n)
