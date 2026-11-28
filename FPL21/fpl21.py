import pandas as pd

df = pd.read_csv("students.csv")
df["Total"] = df["Maths"] + df["Science"]
filtered = df[df["Total"] > 150]
filtered.to_csv("filtered_students.csv", index=False)
print("All students with Total:")
print(df)
print("Students with Total greater than 150:")
print(filtered)
print("Filtered rows saved to filtered_students.csv")
