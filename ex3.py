
import matplotlib.pyplot as plt
import numpy as np

x, pts = 4.0, [4.0]

for i in range(5):
    x = x - 0.1*(2*x)
    pts.append(x)
    print("Iteration", i+1, ": x =", round(x, 5))

t = np.linspace(-4.5, 4.5, 100)

plt.plot(t, t**2)
plt.plot(pts, [p**2 for p in pts], 'ro--')
plt.title("Gradient Descent on f(x)=x^2")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.show()
