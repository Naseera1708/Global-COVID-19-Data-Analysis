import pandas as pd
import numpy as np
import os

# Load cleaned dataset
file_path = "data/processed/cleaned_covid_data.csv"
df = pd.read_csv(file_path, low_memory=False)

print("\nGLOBAL COVID-19 DATA ANALYSIS")
print("=" * 55)

# 1. Total COVID-19 cases
total_cases = df["total_cases"].sum()
print("\n1. Total Reported Cases Across Country-Date Records:")
print(total_cases)

# 2. Total reported deaths
total_deaths = df["total_deaths"].sum()
print("\n2. Total Reported Deaths Across Country-Date Records:")
print(total_deaths)

# 3. Country with highest recorded cases
country_cases = df.groupby("country")["total_cases"].max()
highest_cases_country = country_cases.idxmax()

print("\n3. Country with Highest Recorded Cases:")
print(highest_cases_country)
print("Cases:", country_cases.max())

# 4. Country with highest recorded deaths
country_deaths = df.groupby("country")["total_deaths"].max()
highest_deaths_country = country_deaths.idxmax()

print("\n4. Country with Highest Recorded Deaths:")
print(highest_deaths_country)
print("Deaths:", country_deaths.max())

# 5. Country-wise vaccination analysis
country_vaccinations = df.groupby("country")["people_fully_vaccinated"].max()
highest_vaccination_country = country_vaccinations.idxmax()

print("\n5. Country with Highest Fully Vaccinated Count:")
print(highest_vaccination_country)
print("Fully Vaccinated:", country_vaccinations.max())

# 6. Overall country count
total_countries = df["country"].nunique()

print("\n6. Number of Unique Countries and Territories:")
print(total_countries)

# 7. Average daily new cases
average_new_cases = df["new_cases"].mean()

print("\n7. Average New Cases Per Country-Date Record:")
print(round(average_new_cases, 2))

# 8. Average daily new deaths
average_new_deaths = df["new_deaths"].mean()

print("\n8. Average New Deaths Per Country-Date Record:")
print(round(average_new_deaths, 2))

# 9. Save analysis summary
os.makedirs("outputs", exist_ok=True)

with open("outputs/analysis_summary.txt", "w", encoding="utf-8") as file:
    file.write("GLOBAL COVID-19 DATA ANALYSIS SUMMARY\n")
    file.write("=" * 55 + "\n\n")

    file.write(f"Total reported cases across country-date records: {total_cases}\n")
    file.write(f"Total reported deaths across country-date records: {total_deaths}\n")
    file.write(f"Country with highest recorded cases: {highest_cases_country}\n")
    file.write(f"Highest recorded cases: {country_cases.max()}\n")
    file.write(f"Country with highest recorded deaths: {highest_deaths_country}\n")
    file.write(f"Highest recorded deaths: {country_deaths.max()}\n")
    file.write(f"Country with highest fully vaccinated count: {highest_vaccination_country}\n")
    file.write(f"Highest fully vaccinated count: {country_vaccinations.max()}\n")
    file.write(f"Number of unique countries and territories: {total_countries}\n")
    file.write(f"Average new cases per country-date record: {average_new_cases:.2f}\n")
    file.write(f"Average new deaths per country-date record: {average_new_deaths:.2f}\n")

print("\nAnalysis summary saved successfully!")
