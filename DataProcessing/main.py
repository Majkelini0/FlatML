import pandas as pd

# Load the dataset
df = pd.read_csv("Data/apartments_pl_2024_06.csv")

# Columns to remove
columns_to_drop = ["type", "condition", "buildingMaterial"]

# Drop the columns (ignore if they don't exist)
df = df.drop(columns=columns_to_drop, errors="ignore")

# Save the new dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("Columns removed and new file saved as 'cleaned_dataset.csv'.")
