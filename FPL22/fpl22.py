import pandas as pd

df = pd.read_csv("students.csv")
mean_science = df["Science"].mean()
df["Science"] = df["Science"].fillna(mean_science)
df["Total"] = df["Maths"] + df["Science"]
df.to_csv("cleaned_students.csv", index=False)
max_total = df["Total"].max()
toppers = df[df["Total"] == max_total]
print("Mean of Science marks:", mean_science)
print("Students after filling missing Science marks:")
print(df)
print("Student(s) with maximum total marks:")
print(toppers)
print("Cleaned data saved to cleaned_students.csv")
