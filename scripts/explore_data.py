import pandas as pd
import os

# Dataset path
file_path = os.path.join("data", "raw", "compact.csv")

# Load dataset
df = pd.read_csv(file_path, low_memory=False)

print("\nGLOBAL COVID-19 DATASET EXPLORATION")
print("=" * 50)

print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. First Five Records:")
print(df.head())

print("\n3. Column Names:")
print(df.columns.tolist())

print("\n4. Dataset Information:")
df.info()

print("\n5. Missing Values:")
print(df.isnull().sum())

print("\n6. Duplicate Records:")
print(df.duplicated().sum())

print("\n7. Statistical Summary:")
print(df.describe(include="all"))

# Display dataset dimensions and column names
print("\nDATASET PREVIEW")
print("=" * 50)

print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))

print("\nAvailable Columns:")
for column in df.columns:
    print("-", column)

print("\nFirst 10 Records:")
print(df.head(10).to_string(index=False))

# Save dataset information
os.makedirs("outputs", exist_ok=True)

with open("outputs/dataset_summary.txt", "w", encoding="utf-8") as file:
    file.write("GLOBAL COVID-19 DATASET SUMMARY\n")
    file.write("=" * 50 + "\n\n")

    file.write(f"Total Rows: {df.shape[0]}\n")
    file.write(f"Total Columns: {df.shape[1]}\n\n")

    file.write("Column Names:\n")
    for column in df.columns:
        file.write(f"- {column}\n")

    file.write("\nMissing Values:\n")
    file.write(df.isnull().sum().to_string())

    file.write("\n\nDuplicate Records:\n")
    file.write(str(df.duplicated().sum()))

print("\nDataset summary saved successfully!")
