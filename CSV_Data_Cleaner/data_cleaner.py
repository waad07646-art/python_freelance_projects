
import pandas as pd

# Read the CSV file
df = pd.read_csv("CSV_Data_cleaner/data.csv")

# Remove duplicate rows
df = df.drop_duplicates()

# Remove empty rows
df = df.dropna(how="all")

# Clean column names
df.columns = df.columns.str.strip().str.lower()

# Save the cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Data cleaning completed successfully!")
print("Cleaned file saved as cleaned_data.csv")
