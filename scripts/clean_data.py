import pandas as pd
import os

# Define file paths
input_file = "data/raw/compact.csv"
output_file = "data/processed/cleaned_covid_data.csv"

# Load the original dataset
df = pd.read_csv(input_file, low_memory=False)

print("COVID-19 DATA CLEANING")
print("=" * 50)

# Display original dataset information
print("\nOriginal Dataset Shape:", df.shape)

# Convert date column to datetime format
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Remove duplicate records
df.drop_duplicates(inplace=True)

# Handle missing values in important numerical columns
important_columns = [
    "total_cases",
    "new_cases",
    "total_deaths",
    "new_deaths",
    "total_vaccinations",
    "people_vaccinated",
    "people_fully_vaccinated"
]

for column in important_columns:
    df[column] = df.groupby("country")[column].transform(
        lambda values: values.fillna(0)
    )

# Sort records by country and date
df.sort_values(
    by=["country", "date"],
    inplace=True
)

# Reset index
df.reset_index(drop=True, inplace=True)

# Create output directory
os.makedirs("data/processed", exist_ok=True)

# Save cleaned dataset
df.to_csv(output_file, index=False)

# Display cleaning results
print("\nCleaned Dataset Shape:", df.shape)
print("\nRemaining Missing Values:")
print(df[important_columns].isnull().sum())

print("\nDuplicate Records:", df.duplicated().sum())

print("\nCleaned dataset saved successfully!")
print("Output File:", output_file)
