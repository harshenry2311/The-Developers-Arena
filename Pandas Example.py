import pandas as pd

# Create DataFrame
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "Age": [25, 30, 35, None, 28],
    "Score": [85, 90, 95, 88, None]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

# Remove missing values
df_clean = df.dropna()

# Group by Age and calculate average score
df_grouped = df_clean.groupby("Age")["Score"].mean()

print("\nCleaned DataFrame:")
print(df_clean)
print("\nGrouped Data:")
print(df_grouped)
