
import numpy as np
import pandas as pd

df = pd.DataFrame({
    "Name": ["Arun", "Banu", "Charan", "Divya", "Esha", "Farhan"],
    "Python": [80, 65, 90, 55, 75, 88],
    "Java": [75, 70, 85, 60, 80, 90],
    "ML": [85, 60, 95, 65, 70, 92],
    "Attendance": [90, 80, 95, 70, 85, 92]
})

print(df.head(3))

print("Rows, Columns:", df.shape)

print(df[["Python", "Java", "ML"]].mean().round(2))

print("Top ML:", df.loc[df.ML.idxmax(), "Name"])

print(df[df.Python > 75])

df["Total"] = df[["Python", "Java", "ML"]].sum(axis=1)

df["Average"] = (df.Total/3).round(2)

df = df.sort_values("Average", ascending=False)

print(df.to_string(index=False))

df.to_csv("students.csv", index=False)
