import seaborn as sns
import pandas as pd

# Create sample DataFrame
data = {
    "City": ["Paris", "London", "Paris", "Berlin", "Berlin", "London"],
    "Temperature": [18, 21, 20, 22, 19, 19],
    "Humidity": [55, 65, 60, 58, 70, 68]
}
df = pd.DataFrame(data)

# Scatter plot with regression line
sns.lmplot(x="Temperature", y="Humidity", data=df, hue="City", markers=["o", "s", "D"])
plt.title("Temperature vs Humidity by City")
plt.show()

# Heatmap example
pivot = df.pivot_table(values="Humidity", index="City", columns="Temperature")
sns.heatmap(pivot, annot=True, cmap="coolwarm")
plt.title("Humidity Heatmap")
plt.show()
