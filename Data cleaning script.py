# Remove duplicates and filter out values less than 10
data = [5, 12, 7, 12, 20, 5, 30]

# Remove duplicates using set, then back to list
unique_data = list(set(data))

# Filter values
cleaned_data = [x for x in unique_data if x >= 10]

print("Original data:", data)
print("Cleaned data:", cleaned_data)
