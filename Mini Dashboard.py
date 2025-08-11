import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# Sample dataset
df = pd.DataFrame({
    "City": ["Paris", "London", "Paris", "Berlin", "Berlin", "London", "London", "Paris"],
    "Temperature": [18, 21, 20, 22, 19, 19, 20, 21],
    "Humidity": [55, 65, 60, 58, 70, 68, 66, 62]
})

# Figure setup
plt.figure(figsize=(10, 6))

# Scatter plot
plt.subplot(2, 2, 1)
sns.scatterplot(x="Temperature", y="Humidity", hue="City", data=df)
plt.title("Scatter: Temp vs Humidity")

# Histogram
plt.subplot(2, 2, 2)
sns.histplot(df["Temperature"], bins=5, kde=True, color="orange")
plt.title("Temperature Distribution")

# Boxplot
plt.subplot(2, 2, 3)
sns.boxplot(x="City", y="Humidity", data=df)
plt.title("Humidity by City")

# Heatmap
plt.subplot(2, 2, 4)
pivot = df.pivot_table(values="Humidity", index="City", columns="Temperature")
sns.heatmap(pivot, annot=True, cmap="coolwarm")
plt.title("Humidity Heatmap")

plt.tight_layout()
plt.show()
