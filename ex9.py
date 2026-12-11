
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("StudentsPerformance.csv")

# First 10 rows
print("First 10 rows")
print(df.head(10).to_string(index=False))

# Last 5 rows
print("\nLast 5 rows")
print(df.tail(5).to_string(index=False))

# Dataset shape
print("\nShape (rows, columns):", df.shape)

# Data types
print("\nData types")
print(df.dtypes)

# Missing values
print("\nMissing values per column")
print(df.isnull().sum())

# Duplicate rows
print("\nDuplicate rows:", df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Select score columns
scores = ["math score", "reading score", "writing score"]

# Statistical analysis
s = pd.DataFrame({
    "Mean": df[scores].mean(),
    "Median": df[scores].median(),
    "Mode": df[scores].mode().iloc[0],
    "Std": df[scores].std()
})

print("\nStatistical Summary")
print(s.round(2))

# Handle missing values
for c in df.columns:
    if df[c].isnull().any():
        if pd.api.types.is_numeric_dtype(df[c]):
            df[c] = df[c].fillna(df[c].median())
        else:
            df[c] = df[c].fillna(df[c].mode().iloc[0])

print("\nMissing values after cleaning:")
print(df.isnull().sum().sum())

# Histograms
fig, ax = plt.subplots(1, 3, figsize=(12, 3))

for a, c in zip(ax, scores):
    a.hist(df[c], bins=20, edgecolor="black")
    a.set_title("Histogram of " + c)

plt.tight_layout()
plt.show()

# Box plots
fig, ax = plt.subplots(1, 3, figsize=(12, 3))

for a, c in zip(ax, scores):
    a.boxplot(df[c])
    a.set_title("Box plot of " + c)

plt.tight_layout()
plt.show()

# Correlation heatmap
plt.figure(figsize=(5.5, 4))

sns.heatmap(
    df[scores].corr(),
    annot=True,
    fmt=".2f",
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()

# Scatter plots
fig, ax = plt.subplots(1, 2, figsize=(9, 3.5))

ax[0].scatter(
    df["reading score"],
    df["writing score"],
    s=10
)

ax[0].set_xlabel("Reading score")
ax[0].set_ylabel("Writing score")

ax[1].scatter(
    df["math score"],
    df["reading score"],
    s=10
)

ax[1].set_xlabel("Math score")
ax[1].set_ylabel("Reading score")

plt.tight_layout()
plt.show()

# Outlier detection using IQR
for c in scores:
    q1, q3 = df[c].quantile([0.25, 0.75])
    i = q3 - q1

    outliers = (
        (df[c] < q1 - 1.5*i) |
        (df[c] > q3 + 1.5*i)
    )

    print(c, "outliers:", outliers.sum())

# Save cleaned dataset
df.to_csv("StudentsPerformance_cleaned.csv", index=False)

print("\nSaved StudentsPerformance_cleaned.csv")
