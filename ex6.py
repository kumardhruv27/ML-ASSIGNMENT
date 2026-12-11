
import pandas as pd
import matplotlib.pyplot as plt

d = pd.DataFrame({
    "Hours": [2, 3, 4, 5, 6, 7],
    "Marks": [40, 45, 50, 60, 65, 75]
})

print("r =", round(d.Hours.corr(d.Marks), 4))

print(d.corr().round(4))

plt.scatter(d.Hours, d.Marks)
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()
