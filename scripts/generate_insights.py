import pandas as pd
import numpy as np
import os

# --------------------------------------------------
# 1. LOAD THE CLEANED DATASET
# --------------------------------------------------

file_path = "data/processed/cleaned_covid_data.csv"

df = pd.read_csv(file_path, low_memory=False)

df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\nGLOBAL COVID-19 DATA INSIGHTS")
print("=" * 60)

# --------------------------------------------------
# 2. FILTER INDIVIDUAL COUNTRY RECORDS
# --------------------------------------------------

countries = df[
    df["code"].notna() &
    df["continent"].notna()
].copy()

# --------------------------------------------------
# 3. COUNTRY-WISE MAXIMUM CASES AND DEATHS
# --------------------------------------------------

country_summary = countries.groupby(
    ["country", "code"]
).agg(
    total_cases=("total_cases", "max"),
    total_deaths=("total_deaths", "max"),
    fully_vaccinated=("people_fully_vaccinated", "max"),
    population=("population", "max"),
    vaccination_rate=("people_fully_vaccinated_per_hundred", "max")
).reset_index()

# --------------------------------------------------
# 4. COUNTRY WITH HIGHEST REPORTED CASES
# --------------------------------------------------

cases_data = country_summary.dropna(subset=["total_cases"])

highest_cases = cases_data.loc[
    cases_data["total_cases"].idxmax()
]

print("\n1. COUNTRY WITH HIGHEST REPORTED CASES")
print("Country:", highest_cases["country"])
print("Cases:", f"{highest_cases['total_cases']:,.0f}")

# --------------------------------------------------
# 5. COUNTRY WITH HIGHEST REPORTED DEATHS
# --------------------------------------------------

deaths_data = country_summary.dropna(subset=["total_deaths"])

highest_deaths = deaths_data.loc[
    deaths_data["total_deaths"].idxmax()
]

print("\n2. COUNTRY WITH HIGHEST REPORTED DEATHS")
print("Country:", highest_deaths["country"])
print("Deaths:", f"{highest_deaths['total_deaths']:,.0f}")

# --------------------------------------------------
# 6. COUNTRY WITH HIGHEST FULLY VACCINATED COUNT
# --------------------------------------------------

vaccination_data = country_summary.dropna(
    subset=["fully_vaccinated"]
)

highest_vaccination = vaccination_data.loc[
    vaccination_data["fully_vaccinated"].idxmax()
]

print("\n3. COUNTRY WITH HIGHEST FULLY VACCINATED COUNT")
print("Country:", highest_vaccination["country"])
print(
    "Fully Vaccinated:",
    f"{highest_vaccination['fully_vaccinated']:,.0f}"
)

# --------------------------------------------------
# 7. COUNTRY WITH HIGHEST VACCINATION RATE
# --------------------------------------------------

rate_data = country_summary.dropna(
    subset=["vaccination_rate"]
)

highest_rate = rate_data.loc[
    rate_data["vaccination_rate"].idxmax()
]

print("\n4. COUNTRY WITH HIGHEST VACCINATION RATE")
print("Country:", highest_rate["country"])
print(
    "Vaccination Rate:",
    f"{highest_rate['vaccination_rate']:.2f}%"
)

# --------------------------------------------------
# 8. GLOBAL COVID-19 SUMMARY
# --------------------------------------------------

world_data = df[df["country"] == "World"].copy()

if not world_data.empty:

    latest_world = world_data.sort_values("date").iloc[-1]

    print("\n5. GLOBAL COVID-19 SUMMARY")
    print("Latest Available Date:", latest_world["date"])

    print(
        "Reported Total Cases:",
        latest_world["total_cases"]
    )

    print(
        "Reported Total Deaths:",
        latest_world["total_deaths"]
    )

    print(
        "Total Vaccinations:",
        latest_world["total_vaccinations"]
    )

else:
    latest_world = None
    print("\nWorld aggregate data is unavailable.")

# --------------------------------------------------
# 9. COUNTRY COUNT AND DATE RANGE
# --------------------------------------------------

total_countries = countries["country"].nunique()

start_date = df["date"].min()
end_date = df["date"].max()

print("\n6. DATASET COVERAGE")
print("Number of Countries:", total_countries)
print("Starting Date:", start_date)
print("Ending Date:", end_date)

# --------------------------------------------------
# 10. TOP 10 COUNTRIES BY REPORTED CASES
# --------------------------------------------------

top_10_cases = cases_data.nlargest(10, "total_cases")

print("\n7. TOP 10 COUNTRIES BY REPORTED CASES")
print(
    top_10_cases[["country", "total_cases"]].to_string(index=False)
)

# --------------------------------------------------
# 11. TOP 10 COUNTRIES BY REPORTED DEATHS
# --------------------------------------------------

top_10_deaths = deaths_data.nlargest(10, "total_deaths")

print("\n8. TOP 10 COUNTRIES BY REPORTED DEATHS")
print(
    top_10_deaths[["country", "total_deaths"]].to_string(index=False)
)

# --------------------------------------------------
# 12. SAVE INSIGHTS TO A TEXT FILE
# --------------------------------------------------

os.makedirs("outputs", exist_ok=True)

output_file = "outputs/covid19_insights.txt"

with open(output_file, "w", encoding="utf-8") as file:

    file.write("GLOBAL COVID-19 DATA ANALYSIS - KEY INSIGHTS\n")
    file.write("=" * 65 + "\n\n")

    file.write("1. COUNTRY WITH HIGHEST REPORTED CASES\n")
    file.write(f"Country: {highest_cases['country']}\n")
    file.write(
        f"Reported Cases: {highest_cases['total_cases']:,.0f}\n\n"
    )

    file.write("2. COUNTRY WITH HIGHEST REPORTED DEATHS\n")
    file.write(f"Country: {highest_deaths['country']}\n")
    file.write(
        f"Reported Deaths: {highest_deaths['total_deaths']:,.0f}\n\n"
    )

    file.write("3. COUNTRY WITH HIGHEST FULLY VACCINATED COUNT\n")
    file.write(f"Country: {highest_vaccination['country']}\n")
    file.write(
        f"Fully Vaccinated: "
        f"{highest_vaccination['fully_vaccinated']:,.0f}\n\n"
    )

    file.write("4. COUNTRY WITH HIGHEST VACCINATION RATE\n")
    file.write(f"Country: {highest_rate['country']}\n")
    file.write(
        f"Vaccination Rate: {highest_rate['vaccination_rate']:.2f}%\n\n"
    )

    file.write("5. DATASET COVERAGE\n")
    file.write(f"Number of Countries: {total_countries}\n")
    file.write(f"Starting Date: {start_date}\n")
    file.write(f"Ending Date: {end_date}\n\n")

    if latest_world is not None:
        file.write("6. GLOBAL COVID-19 SUMMARY\n")
        file.write(f"Latest Available Date: {latest_world['date']}\n")
        file.write(
            f"Reported Total Cases: {latest_world['total_cases']}\n"
        )
        file.write(
            f"Reported Total Deaths: {latest_world['total_deaths']}\n"
        )
        file.write(
            f"Total Vaccinations: {latest_world['total_vaccinations']}\n\n"
        )

    file.write("7. TOP 10 COUNTRIES BY REPORTED CASES\n")
    file.write(
        top_10_cases[["country", "total_cases"]].to_string(index=False)
    )

    file.write("\n\n8. TOP 10 COUNTRIES BY REPORTED DEATHS\n")
    file.write(
        top_10_deaths[["country", "total_deaths"]].to_string(index=False)
    )

print("\n" + "=" * 60)
print("COVID-19 INSIGHTS GENERATED SUCCESSFULLY!")
print("Output File:", output_file)
