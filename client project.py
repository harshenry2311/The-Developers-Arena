import pandas as pd

# Sample dataset
data = {
    "City": ["Paris", "London", "Paris", "Berlin", "Berlin", "London"],
    "Temperature": [18, None, 20, 22, None, 19],
    "Humidity": [55, 65, 60, None, 70, 68]
}

df = pd.DataFrame(data)

# Step 1: Remove missing values
df_clean = df.dropna()

# Step 2: Calculate average temperature and humidity per city
df_avg = df_clean.groupby("City").agg({
    "Temperature": "mean",
    "Humidity": "mean"
})

print("Original DataFrame:\n", df)
print("\nCleaned DataFrame:\n", df_clean)
print("\nAverage per City:\n", df_avg)
