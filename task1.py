import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("dataset/titanic.csv")

# Display first 5 rows
print(df.head())

# -----------------------------
# Bar Chart: Gender Distribution
# -----------------------------
gender_counts = df["Sex"].value_counts()

plt.figure(figsize=(6, 4))
gender_counts.plot(kind="bar", color=["skyblue", "lightcoral"])

plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Count")

plt.savefig("output/bar_chart.png")
plt.show()

# -----------------------------
# Histogram: Age Distribution
# -----------------------------
plt.figure(figsize=(8, 5))

plt.hist(df["Age"].dropna(), bins=20, color="green", edgecolor="black")

plt.title("Age Distribution")
plt.xlabel("Age")
plt.ylabel("Frequency")

plt.savefig("output/histogram.png")
plt.show()